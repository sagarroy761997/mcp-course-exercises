#!/bin/zsh
# Launcher: fetches the GitHub token from the gh CLI at run time, so no token is stored in any config file.
export GITHUB_PERSONAL_ACCESS_TOKEN="$(gh auth token)"
exec npx -y @modelcontextprotocol/server-github
