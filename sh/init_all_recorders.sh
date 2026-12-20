#!/bin/bash
# usage sh/init_all_recorders.sh [day]

path=`pwd`
export PYTHONPATH=$path:$PYTHONPATH

day=$(python util/sh_util.py get_today)

if [ $# -eq 1 ]
then
	day=$1
fi

echo python tool/properties_tool.py init_recorder $day
python tool/properties_tool.py init_recorder $day

echo python engine/caop/buyer/jtemp/collect_tool.py init_recorder $day
python engine/caop/buyer/jtemp/collect_tool.py init_recorder $day

echo python tool/collect_codes_tool.py init_recorder $day
python tool/collect_codes_tool.py init_recorder $day

echo python engine/caop/eif/collect_tool.py init_recorder $day
python engine/caop/eif/collect_tool.py init_recorder $day

