#!/bin/bash
python import_orders.py && python clean_orders.py && python daily_report.py
