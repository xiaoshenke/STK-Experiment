#!/bin/bash

path=`pwd`
export PYTHONPATH=$path:$PYTHONPATH

day=`date +'%Y-%m-%d'`
template=#
template2=#
now=0
time_str=#
mode='now'
pool='0'
spacing='0'
operate='flush'
ignore_cache=0
chain_id=-1

if [ $# -lt 1 ]
then
	echo Usage: sh/chain/gene/run_template.sh template [--day ] 
	exit 2
fi

while [ -n "$1" ]
do 
	case "$1" in 
	-day | --day)
		shift
		day=$1
		;;
	-time_str | --time_str)
		shift
		time_str=$1
		;;
	-mode | --mode)
		shift
		mode=$1
		;;
 	-pool | --pool)
		shift
		pool=$1
		;;
	-spacing | --spacing | -space | --space)
                shift
                spacing=$1
                ;;
	-chain_id | --chain_id | --chain)
		shift
		chain_id=$1
		;;
	-operate | --operate)
		shift
		operate=$1
		;;
	-ignore_cache | --ignore_cache | -ignore | --ignore)
		shift
		ignore_cache=$1
		;;
	*)
		# set value to type|flush_type by now-flag
		if [ $now -eq 0 ]
		then
			template=$1
		elif [ $now -eq 1 ]
		then
			#template2=$1
			operate=$1
		elif [ $now -eq 2 ]
		then
			day=$1
		fi
		declare -i now=$now+1
		;;
	esac
	shift
done

echo python realtime/observe/chain.py run_template $template --day $day --mode $mode --time_str $time_str --operate $operate --pool $pool --spacing $spacing
python realtime/observe/chain.py run_template $template --day $day --mode $mode --time_str $time_str --operate $operate --ignore_cache $ignore_cache --pool $pool --spacing $spacing
