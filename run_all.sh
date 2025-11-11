#!/bin/bash
echo "=== 管理会计分析系统 ==="
echo "激活虚拟环境..."
source ma_env/bin/activate

echo "=== 运行成本性态分析 ==="
python3 cost_behavior.py

echo "=== 运行营运管理分析 ==="
python3 operation_management.py

echo "=== 运行预测分析 ==="
python3 forecasting.py

echo "=== 运行长期投资决策分析 ==="
python3 investment_decision.py

echo "=== 运行全面预算分析 ==="
python3 budgeting.py

echo "=== 运行作业成本法分析 ==="
python3 activity_based_costing.py

echo "=== 运行绩效评价分析 ==="
python3 performance_evaluation.py

echo "=== 所有分析完成 ==="
