#!/bin/sh

# ADAPTADOR CLIENTE
# LPLA-br 14/11/2025

if [[ $1 == "-h" || $1 == "--help" ]]; then
  /usr/bin/python ./backend.py -h;
  exit 0;
elif [[ $1 == "" ]]; then
  /usr/bin/python ./backend.py;
  exit 0;
fi

/usr/bin/python ./backend.py $1 $2 | tr '\n' ' ' | grep -o 'English to Latin.*<!--' | sed -E 's/\$.*\);//g; s/\t/ /g; s/ {2,99}/ /g; s/((English to Latin|verb|voice|Age|Area|Source))/\n\1\n/g; s/://g'
exit 0;

formatarSaidaBruta;
