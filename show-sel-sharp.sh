#!/bin/bash

if [ "$#" -ne 2 ]; then
  echo "Invalid argument count"
  exit 1
fi

src=$1
dst=$2

#feh -. $1 &
#feh_pid=$!
scrot -s -o "$dst"
#kill $feh_pid
sharpen "$dst" "$dst"
echo "<img src=\"$dst\" alt=\"\" style=\"width:80ch;\">"
