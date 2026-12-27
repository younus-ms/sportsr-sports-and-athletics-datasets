#!/usr/bin/env bash
# Downloads the exact source used to build this app.
set -euo pipefail
mkdir -p raw && cd raw
curl -sSLO https://cran.r-project.org/src/contrib/sportsR_0.1.0.tar.gz
echo "fb1503b0efdb9f6a6a80f1887b71ee94  sportsR_0.1.0.tar.gz" | md5sum -c -
tar xzf sportsR_0.1.0.tar.gz
(cd sportsR && md5sum -c MD5 --quiet data/*.rda)
echo "OK: tarball and data files match the published checksums"
cat <<'URLS'
package page  https://cran.r-project.org/web/packages/sportsR/index.html
tarball       https://cran.r-project.org/src/contrib/sportsR_0.1.0.tar.gz
repository    https://github.com/lightbluetitan/sportsr
website       https://lightbluetitan.github.io/sportsr/
reference     https://cran.r-project.org/web/packages/sportsR/sportsR.pdf
DOI           https://doi.org/10.32614/CRAN.package.sportsR
URLS
