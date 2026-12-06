#!/bin/bash

path=`pwd`
export PYTHONPATH=$path:$PYTHONPATH

day=$(python util/sh_util.py get_today)

template=#
now=0
time_str=#
mode='now'
operate='flush'
with_logic=-1
ignore_cache=0
chain_id=-1
action='0'
basic_eva='0'

if [ $# -lt 2 ]
then
	echo Usage: sh/pool/gene/by_market.sh template [--day ] 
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
	-ignore_cache | --ignore_cache | -ignore | --ignore)
		shift
		ignore_cache=$1
		;;
	-action| --action | -act | --act)
		shift
		action=$1
		;;
	-chain_id | --chain_id | --chain)
		shift
		chain_id=$1
		;;
	-operate| --operate)
		shift
		operate=$1
		;;
        -with_logic | --with_logic | -logic| --logic)
		shift
		with_logic=$1
		;;
	*)
		# set value to type|flush_type by now-flag
		if [ $now -eq 0 ]
		then
			template=$1
		elif [ $now -eq 1 ]
		then
			day=$1
		fi
		declare -i now=$now+1
		;;
	esac
	shift
done

echo python engine/gene/pool/market/cli.py generate $template --day $day --mode $mode --time_str $time_str --chain_id $chain_id --action $action 
python engine/gene/pool/market/cli.py generate $template --day $day --mode $mode --time_str $time_str --chain_id $chain_id --action $action 
