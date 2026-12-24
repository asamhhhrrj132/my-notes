#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""海淘二手到手价计算器 v1
用法: python3 quote.py 商品价 运费 [费率%] [服务费%]
例:  python3 quote.py 1200 85 13 12    # 商品 1200 元、运费 85 元、行邮税 13%、服务费 12%
"""
import sys

def main():
    if len(sys.argv) < 3:
        print("用法: python3 quote.py <商品价> <运费> [税率%] [服务费%]"); return
    price = float(sys.argv[1]); ship = float(sys.argv[2])
    tax_rate = float(sys.argv[3]) if len(sys.argv) > 3 else 13
    fee_rate = float(sys.argv[4]) if len(sys.argv) > 4 else 12
    subtotal = price + ship
    tax = subtotal * tax_rate / 100
    fee = (price + ship) * fee_rate / 100
    total = subtotal + tax + fee
    print(f"商品 {price:.0f} + 运费 {ship:.0f} = {subtotal:.0f}")
    print(f"税费 {tax_rate:.0f}% = {tax:.0f}  服务费 {fee_rate:.0f}% = {fee:.0f}")
    print(f"客户到手价 ≈ {total:.0f} 元   你赚 ≈ {fee:.0f} 元")
    print(f"客户自己买的总成本 = {subtotal+tax:.0f} 元（对比：他省 {fee:.0f} 或你贵 {fee:.0f}）")

if __name__ == "__main__":
    main()
