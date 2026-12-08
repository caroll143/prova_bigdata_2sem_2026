#!/usr/bin/env bash

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [ "$#" -eq 0 ]; then
    echo "Erro: informe o estágio a ser executado." >&2
    exit 1
fi

STAGE="$1"
shift

case "$STAGE" in
    wordcount)
        exec python "$SCRIPT_DIR/src/wordcount.py" "$@"
        ;;
    stream)
        exec python "$SCRIPT_DIR/src/stream.py" "$@"
        ;;
    nosql)
        exec python "$SCRIPT_DIR/src/nosql.py" "$@"
        ;;
    *)
        echo "Erro: estágio desconhecido: $STAGE" >&2
        exit 1
        ;;
esac