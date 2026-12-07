import json
import re
import subprocess
from common import configure_git, get_changed_files

VERSION_REGEX = re.compile(r"(#\s*main\s*\r?\n)?FROM .+:(?P<version>\S+)(?:\s+AS.+)?")
GIT_TAG_REGEX = re.compile(r"containers/(?P<container>.+)/(?P<downstream_tag>(?P<upstream_tag>.+)-pb(?P<build_number>\d+))")

changed_files = get_changed_files()
configure_git()

parsed_git_tags = [
    GIT_TAG_REGEX.match(t) for t in
    subprocess.check_output(["git", "tag", "-l", "containers/*/*-pb*"], text=True).split()
]
containers = []

for path in changed_files:
    if path.startswith("containers/"):
        containers.append(path.split("/")[1])

containers = list(set(containers))
to_build = []

for c in containers:
    with open(f"containers/{c}/Dockerfile") as f:
        dockerfile = f.read()

    versions = VERSION_REGEX.findall(dockerfile)
    if len(versions) == 1:
        final_version = versions[0][1]
    else:
        for main_line, v in versions:
            if main_line:
                final_version = v
                break
    # TODO: support Dockerfiles without a FROM line

    current_build_numbers = [
        int(match.group("build_number")) for match in parsed_git_tags if c == match.group("container")
    ]
    if len(current_build_numbers) == 0:
        build_number = 1
    else:
        build_number = max(current_build_numbers)
        build_number += 1

    to_build.append({"container": c, "version": f"{final_version}-pb{build_number}"})

print("Got to_build of:")
print(json.dumps(to_build))

for target in to_build:
    container = target["container"]
    version = target["version"]
    tag = f"containers/{container}/{version}"
    print(f"Creating tag: {tag}")
    subprocess.run(["git", "tag", tag], check=True)
    subprocess.run(["git", "push", "origin", tag], check=True)
