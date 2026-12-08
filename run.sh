#!/usr/bin/env bash

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [ "$#" -eq 0 ]; then
    echo "Erro: informe o estagio a ser executado." >&2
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
    rdd)
        exec python "$SCRIPT_DIR/src/rdd.py" "$@"
        ;;
    sql)
        exec python "$SCRIPT_DIR/src/sql.py" "$@"
        ;;
    ml)
        exec python "$SCRIPT_DIR/src/ml.py" "$@"
        ;;
    nlp)
        exec python "$SCRIPT_DIR/src/nlp.py" "$@"
        ;;
    dw)
        exec python "$SCRIPT_DIR/src/dw.py" "$@"
        ;;
    viz)
        exec python "$SCRIPT_DIR/src/viz.py" "$@"
        ;;
    pipeline)
        exec python "$SCRIPT_DIR/src/pipeline.py" "$@"
        ;;
    api)
        exec python "$SCRIPT_DIR/src/api.py" "$@"
        ;;
    *)
        echo "Erro: estagio desconhecido: $STAGE" >&2
        exit 1
        ;;
esac