#!/bin/zsh
# Deploy site/ to photon, the web host for https://backgrounds.sstools.co.
#   scripts/deploy.sh            check, sync, verify
#   scripts/deploy.sh --dry-run  show what would change
# The vhost and docroot are set up by the AWS project; this script only syncs files.
set -euo pipefail
cd "${0:A:h}/.."
HOST=photon
DOCROOT=/var/www/vhosts/backgrounds.sstools.co
URL=https://backgrounds.sstools.co

python3 -I tools/check-backgrounds.py site/catalog.json
python3 -I tools/build-index.py --check
# LFS pointers instead of images would deploy as tiny text files.
if git lfs ls-files | grep -q ' - '; then echo "LFS files not checked out; run git lfs pull" >&2; exit 1; fi

# macOS's bundled rsync has no --chmod, so set modes locally and preserve them with -p.
find site -type d -exec chmod 755 {} +
find site -type f -exec chmod 644 {} +
rsync -rltpv --delete --exclude '.DS_Store' ${1:+$1} site/ "$HOST:$DOCROOT/"
[[ "${1:-}" == "--dry-run" ]] && exit 0

code=$(curl -s -o /dev/null -w '%{http_code} %{content_type}' "$URL/catalog.json")
echo "catalog.json: $code"
[[ "$code" == 200\ application/json* ]] || { echo "unexpected response" >&2; exit 1; }
echo "deployed $URL"
