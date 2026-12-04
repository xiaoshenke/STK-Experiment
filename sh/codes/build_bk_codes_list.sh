#!/bin/bash
# usage sh/report/flush_report.sh [day]

path=`pwd`
export PYTHONPATH=$path:$PYTHONPATH

day=$(python util/sh_util.py get_today)

if [ $# -lt 1 ]
then
	echo Usage: sh/codes/build_bk_codes_list.sh list:BKaa,BKbb [day]
	exit 2
fi

codes='0'
force=0
now=0

while [ -n "$1" ]
do 
	case "$1" in 
	-day | --day)
		shift
		day=$1
		;;
	*)
		if [ $now -eq 0 ]
                then
                        codes=$1
                elif [ $now -eq 1 ]
                then
                        day=$1
		fi
		;;
	esac
	shift
done

echo python tool/build_bk_codes.py build $codes $day
python tool/build_bk_codes.py build $codes $day


