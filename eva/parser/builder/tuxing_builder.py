#!/usr/bin/python
# coding=utf-8

# 判断是否是@strategy.tuxing 包下的类,语义为: 调试良好的图形

import re
from util.df_util import empty
from util.param_util import fix_time_str

def is_tuxing_type(type,debug=False):
	if is_tuxing_type2(type):
		return True

	tmp = type[:3]

	# 只要符合开头的格式 那么就认为是图形算子
	if tmp in [ 'tx:','tx_','tx-','tt:','tt_','tt-' ]:
		return True
	return False

def is_tuxing_type2(type,debug=False):
	from eva.parser.builder.youzi_tuxing_builder import is_yz_tuxing_type
	return is_yz_tuxing_type(type)

def build_tuxing_one(type,debug=False):
	if is_tuxing_type2(type):
		from eva.parser.builder.youzi_tuxing_builder import build_yz_tuxing_one
		return build_yz_tuxing_one(type)

	# 去除前置符
	type = type[3:]
	origin = type

	type = type.replace('_fr_','_').replace('-fr-','_').replace('_from_','_').replace('-from-','_')
	type = type.replace('-','_')
	name = type.split(':')[0]

	eva = None

	if name in [ 'jjrzq_weak' ]:
		eva = try_parse_jjrzq_from_weak_1(type)	

	# 竞价弱转强+前日大阴线
	elif name in [ 'jjrzq_yin' ]:
		eva = try_parse_jjrzq_from_yin_1(type)

	# 竞价弱转强+当前处于箱体底部
	elif name in [ 'jjrzq_dibu' ]:
		eva = try_parse_jjrzq_from_dibu_1(type)

	elif name in [ 'jjrzq_yznianhe','jjrzq_yz_nianhe' ]:
		eva = try_parse_jjrzq_from_yz_nianhe_1(type)

	elif name in [ 'shouri_tupo','srtupo','shouritupo' ]:
		eva = try_parse_shouri_tupo_1(type)

	elif name in [ 'chonggao' ]:
		eva = try_parse_chonggao_1(type)

	elif name == '1day_good_1':
		eva = try_parse_1day_good_1(type)

	elif name == '3days_dis_good_0':
		eva = try_parse_3days_dis_good_0(type)
	elif name == '3days_dis_good_1':
		eva = try_parse_3days_dis_good_1(type)
	elif name == '3days_dis_good_2':
		eva = try_parse_3days_dis_good_2(type)	

	# 效果不佳 最好别使用
	elif name == '3days_dis_up_2':
                eva = try_parse_3days_dis_up_2(type)
	elif name == '3days_dis_jiasu_1':
		eva = try_parse_3days_dis_jiasu_1(type)
	elif name == '3days_dis_jiasu_2':
		eva = try_parse_3days_dis_jiasu_2(type)
	elif name == '3days_dis_qifei_1':
		eva = try_parse_3days_dis_qifei_1(type)

	elif name in [ 'chaoduan_jiasu','chaoduan_jiasu1','chaoduan_jiasu_1' ]:
		eva = try_parse_chaoduan_jiasu_1(type)
	elif name in [ 'jiasu','jiasu1' ]:
		eva = try_parse_jiasu_1(type)
	elif name == 'jiasu2':
		eva = try_parse_jiasu_2(type)

	elif name == 'good':
		eva = try_parse_good_1(type)
	elif name == 'good2':
		eva = try_parse_good_2(type)

	elif name == 'zhuanq':
		eva = try_parse_zhuanq_1(type)

	elif name == 'attack':
		eva = try_parse_attack_1(type)

	elif name in [ 'outxt','outxt1' ]:
		eva = try_parse_outxt_1(type)
	elif name == 'outxt2':
		eva = try_parse_outxt_2(type)
	elif name == 'outxt3':
		eva = try_parse_outxt_3(type)
	elif name == 'outxt11':
		eva = try_parse_outxt_11(type)

	elif name == 'ho2':
		eva = try_parse_ho2_1(type)
	elif name == 'ho3':
                eva = try_parse_ho3_1(type)

	elif name == 'co2':
		eva = try_parse_co2_1(type)
	elif name == 'co3':
                eva = try_parse_co3_1(type)

	elif name in [ 'ishake10','ishake10_1' ]:
		eva = try_parse_ishake10_1(type)

	elif name == 'zhusheng':
		eva = try_parse_zhusheng_1(type)
	elif name in [ 'gw_zhusheng','gaowei_zhusheng' ]:
		eva = try_parse_gaowei_zhusheng_1(type)

	elif name == 'newhigh':
		eva = try_parse_newhigh_1(type)
	elif name == 'reach_btw':
		eva = try_parse_reach_btw_1(type)
	elif name == 'trd_sum' or name == 'trd_sum1':
		eva = try_parse_trd_sum_1(type)
	elif name == 'trd_sum2':
                eva = try_parse_trd_sum_2(type)
	
	# update 2026-01-16: 添加try_single逻辑
	if not eva and may_try_single_type(origin):  
		from eva.parser.builder.single_builder import build_single_one
		return build_single_one(origin)

	if not eva:	
		return eva
	return eva

# 当前不做任何逻辑判断 直接返回true
def may_try_single_type(type):
        return True

# example: tx:gaowei_zhusheng
def try_parse_gaowei_zhusheng_1(type):
	from eva.tuxing.zhushengs_1 import GaoweiZhusheng_1Eva
	return GaoweiZhusheng_1Eva()

# example: tx:zhusheng
def try_parse_zhusheng_1(type):
	from eva.tuxing.zhushengs_1 import Zhusheng_1Eva
	return Zhusheng_1Eva()

# example: ishake10
def try_parse_ishake10_1(type):
	from eva.tuxing.ishakes_1 import IShake10_1Eva
	return IShake10_1Eva()

# example: ho2
def try_parse_ho2_1(type):
	from eva.tuxing.hos_1 import Ho2_1Eva
	return Ho2_1Eva()

# example: ho3
def try_parse_ho3_1(type):
	from eva.tuxing.hos_1 import Ho3_1Eva
	return Ho3_1Eva()

# example: co2
def try_parse_co2_1(type):
	from eva.tuxing.cos_1 import Co2_1Eva
	return Co2_1Eva()

# example: co3
def try_parse_co3_1(type):
	from eva.tuxing.cos_1 import Co3_1Eva
	return Co3_1Eva()

# example: tx:attack
def try_parse_attack_1(type):
	from eva.tuxing.attacks_1 import Attack_1Eva
	return Attack_1Eva()

# example: tx:1day_good_1
def try_parse_1day_good_1(type):
	from eva.tuxing.day1_goods_1 import Day1Good_1Eva
	return Day1Good_1Eva()

# example: tx:3days_dis_qifei_1
def try_parse_3days_dis_qifei_1(type):
	from eva.tuxing.days_dis_qifeis_1 import Days3DisQifei_1Eva
	return Days3DisQifei_1Eva()

# example: tx:3days_dis_jiasu_1
def try_parse_3days_dis_jiasu_1(type):
	from eva.tuxing.days_dis_jiasus_1 import Days3DisJiasu_1Eva
	return Days3DisJiasu_1Eva()


# example: tx:3days_dis_jiasu_2
def try_parse_3days_dis_jiasu_2(type):
	from eva.tuxing.days_dis_jiasus_1 import Days3DisJiasu_2Eva
	return Days3DisJiasu_2Eva()

# example: tx:chaoduan_jiasu
def try_parse_chaoduan_jiasu_1(type):
	from eva.tuxing.chaoduan_jiasus_1 import ChaoduanJiasu_1Eva
	return ChaoduanJiasu_1Eva()

# example: tx:jiasu
def try_parse_jiasu_1(type):
	from eva.tuxing.jiasus_1 import Jiasu_1Eva
	return Jiasu_1Eva()

# example: tx:jiasu2
def try_parse_jiasu_2(type):
	from eva.tuxing.jiasus_1 import Jiasu_2Eva
	return Jiasu_2Eva()


# example: tx:3days_dis_up_2
def try_parse_3days_dis_up_2(type):
	from eva.tuxing.days_dis_ups_1 import Days3DisUp_2Eva
	return Days3DisUp_2Eva()

# example: tx:3days_dis_good_0
def try_parse_3days_dis_good_0(type):
	from eva.tuxing.days_dis_goods_1 import Days3DisGood_0Eva
	return Days3DisGood_0Eva()

# example: tx:3days_dis_good_1
def try_parse_3days_dis_good_1(type):
	from eva.tuxing.days_dis_goods_1 import Days3DisGood_1Eva
	return Days3DisGood_1Eva()

# example: tx:3days_dis_good_2
def try_parse_3days_dis_good_2(type):
	from eva.tuxing.days_dis_goods_1 import Days3DisGood_2Eva
	return Days3DisGood_2Eva()

# example: tx:chonggao
def try_parse_chonggao_1(type):
	from eva.tuxing.chonggaos_1 import Chonggao_1Eva
	return Chonggao_1Eva()

# example: tx:zhuanq
def try_parse_zhuanq_1(type):
	from eva.tuxing.zhuanqs_1 import Zhuanq_1Eva
	return Zhuanq_1Eva()

# example: tx:good
def try_parse_good_1(type):
	from eva.tuxing.goods_1 import Good_1Eva
	return Good_1Eva()

# example: tx:good2
def try_parse_good_2(type):
	from eva.tuxing.goods_1 import Good_2Eva
	return Good_2Eva()

# example: tx:shouritupo
def try_parse_shouri_tupo_1(type):
	from eva.tuxing.shouri_tupos_1 import ShouriTupo_1Eva
	eva = ShouriTupo_1Eva()
	return eva

# example: tx:jjrzq_yin
def try_parse_jjrzq_from_yin_1(type):
	from eva.tuxing.jjrzqs_1 import JJrzqFromYin_1Eva
	eva = JJrzqFromYin_1Eva()

	return eva

# example: tx:jjrzq_from_dibu
def try_parse_jjrzq_from_dibu_1(type):
	from eva.tuxing.jjrzqs_1 import JJrzqFromDibu_1Eva
	eva = JJrzqFromDibu_1Eva()
	
	return eva

# example: tx:jjrzq_yznianhe
def try_parse_jjrzq_from_yz_nianhe_1(type):
	from eva.tuxing.jjrzqs_1 import JJrzqFromYzNianhe_1Eva
	eva = JJrzqFromYzNianhe_1Eva()
	
	return eva

# example: tx:jjrzq_weak
def try_parse_jjrzq_from_weak_1(type):
	from eva.tuxing.jjrzqs_1 import JJrzqFromWeak_1Eva
	eva = JJrzqFromWeak_1Eva()

	return eva

# example: tx:newhigh:len=xx
def try_parse_newhigh_1(type):
	from eva.tuxing.newhighs_1 import Newhigh_1Eva
	eva = Newhigh_1Eva()

	params = type.split(':')
	for p in params[1:]:
		k = p.split('=')
		if k[0] == 'len':
			eva.set_day_len(int(k[1]))
	return eva

# example: tx:reach_btw:len=
def try_parse_reach_btw_1(type):
	from eva.tuxing.reach_btws_1 import ReachBtw_1Eva
	eva = ReachBtw_1Eva()

	params = type.split(':')
	for p in params[1:]:
		k = p.split('=')
		if k[0] == 'len':
			eva.set_day_len(int(k[1]))
	return eva

# example: tx:outxt1:len=
def try_parse_outxt_1(type):
	from eva.tuxing.outxts_1 import Outxt_1Eva
	eva = Outxt_1Eva()

	params = type.split(':')
	for p in params[1:]:
		k = p.split('=')
		if k[0] == 'len':
			eva.set_day_len(int(k[1]))
	return eva

# example: tx:outxt2:len=
def try_parse_outxt_2(type):
	from eva.tuxing.outxts_1 import Outxt_2Eva
	eva = Outxt_2Eva()

	params = type.split(':')
	for p in params[1:]:
		k = p.split('=')
		if k[0] == 'len':
			eva.set_day_len(int(k[1]))
	return eva

# example: tx:outxt3:len=
def try_parse_outxt_3(type):
	from eva.tuxing.outxts_1 import Outxt_3Eva
	eva = Outxt_3Eva()

	params = type.split(':')
	for p in params[1:]:
		k = p.split('=')
		if k[0] == 'len':
			eva.set_day_len(int(k[1]))
	return eva

# example: tx:outxt11:len=
def try_parse_outxt_11(type):
	from eva.tuxing.outxts_1 import Outxt_11Eva
	eva = Outxt_11Eva()

	params = type.split(':')
	for p in params[1:]:
		k = p.split('=')
		if k[0] == 'len':
			eva.set_day_len(int(k[1]))
	return eva

# example: tx:trd_sum:len=
def try_parse_trd_sum_1(type):
	from eva.tuxing.trd_sums_1 import TrdSum_1Eva
	eva = TrdSum_1Eva()

	params = type.split(':')
	for p in params[1:]:
		k = p.split('=')
		if k[0] == 'len':
			eva.set_day_len(int(k[1]))
	return eva

# example: tx:trd_sum2:len=
def try_parse_trd_sum_2(type):
	from eva.tuxing.trd_sums_1 import TrdSum_2Eva
	eva = TrdSum_2Eva()

	params = type.split(':')
	for p in params[1:]:
		k = p.split('=')
		if k[0] == 'len':
			eva.set_day_len(int(k[1]))
	return eva

if __name__ == "__main__":
	pass

