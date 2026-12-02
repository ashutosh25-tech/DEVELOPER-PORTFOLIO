#!/bin/bash

echo "============================"
echo "     SYSTEM INFORMATION"
echo "============================"

echo "Username:"
whoami

echo "Hostname:"
hostname

echo "Current Date:"
date

echo "Current Directory:"
pwd

echo "Disk Usage:"
df -h

echo "Memory Usage:"
free -h

echo "System Uptime:"
uptime

echo "============================"
echo " Script Executed Successfully"
