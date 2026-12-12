#!/bin/bash

name=$1

dot -Tpng "./output/$name.dot" -o "./imgs/$name.png"