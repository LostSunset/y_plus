# -*- coding: utf-8 -*-
"""
Test script for CFD y+ Calculator core functionality.
"""

import sys
from src.calculator import YPlusCalculator, CalculationMethod
from src.fluids_db import get_fluid_database
from src.constants import get_flow_regime


def test_calculator():
    """Test calculator basic functionality."""
    print("=" * 60)
    print("CFD y+ Calculator - Core Module Test")
    print("=" * 60)

    calculator = YPlusCalculator()

    # Test Method 1: y+ = (y * u*) / nu
    print("\n【测试 1】: 方法 1 - y+ = (y × u*) / ν")
    print("-" * 60)

    y = 0.01  # m
    u_star = 1.5  # m/s
    nu = 1.004e-6  # m²/s

    try:
        result = calculator.calculate(
            CalculationMethod.METHOD_1, y, u_star=u_star, nu=nu
        )
        print("输入参数:")
        print(f"  壁距离 (y) = {y} m")
        print(f"  摩擦速度 (u*) = {u_star} m/s")
        print(f"  动力黏度 (ν) = {nu:.6e} m²/s")
        print("\n计算结果:")
        print(f"  Y+ 值 = {result.y_plus:.6f}")
        print(f"  流动体制 = {result.flow_regime.value}")
        print(f"  说明 = {result.regime_description}")
        print(f"  时间戳 = {result.timestamp}")
        print("✓ 方法 1 测试通过")

    except Exception as e:
        print(f"✗ 方法 1 测试失败: {e}")
        return False

    # Test Method 2: y+ = sqrt(rho * tau_w * y) / mu
    print("\n【测试 2】: 方法 2 - y+ = √(ρ × τ_w × y) / μ")
    print("-" * 60)

    y = 0.001  # m
    rho = 998.2  # kg/m³
    tau_w = 0.5  # Pa
    mu = 1.002e-3  # Pa·s

    try:
        result = calculator.calculate(
            CalculationMethod.METHOD_2, y, rho=rho, tau_w=tau_w, mu=mu
        )
        print("输入参数:")
        print(f"  壁距离 (y) = {y} m")
        print(f"  密度 (ρ) = {rho} kg/m³")
        print(f"  壁剪力 (τ_w) = {tau_w} Pa")
        print(f"  动力黏度 (μ) = {mu:.6e} Pa·s")
        print("\n计算结果:")
        print(f"  Y+ 值 = {result.y_plus:.6f}")
        print(f"  流动体制 = {result.flow_regime.value}")
        print(f"  说明 = {result.regime_description}")
        print("✓ 方法 2 测试通过")

    except Exception as e:
        print(f"✗ 方法 2 测试失败: {e}")
        return False

    # Test batch calculation
    print("\n【测试 3】: 批量计算")
    print("-" * 60)

    y_values = [0.0001, 0.001, 0.01, 0.1, 1.0]
    u_star = 1.5
    nu = 1.004e-6

    try:
        batch_result = calculator.batch_calculate(
            CalculationMethod.METHOD_1, y_values, u_star=u_star, nu=nu
        )
        print(f"计算 {len(batch_result.results)} 个 y 值的 y+ 值")
        print(f"计算耗时: {batch_result.calculation_time:.6f} 秒")
        print("\n结果:")
        print(f"{'索引':<5} {'Y 值 (m)':<15} {'Y+ 值':<15} {'流动体制':<20}")
        print("-" * 55)

        for i, result in enumerate(batch_result.results, 1):
            print(
                f"{i:<5} {result.input_params['y']:<15.6e} {result.y_plus:<15.6f} {result.flow_regime.value:<20}"
            )

        print("✓ 批量计算测试通过")

    except Exception as e:
        print(f"✗ 批量计算测试失败: {e}")
        return False

    # Test fluid database
    print("\n【测试 4】: 流体物性资料库")
    print("-" * 60)

    try:
        db = get_fluid_database()
        fluids = db.list_fluid_names()
        print(f"资料库中的流体数量: {len(fluids)}")
        print("可用流体:")

        for name in fluids[:5]:
            fluid = db.get_fluid_by_name(name)
            print(f"  • {name}")
            print(f"    - 密度: {fluid.density} kg/m³")
            print(f"    - 动力黏度: {fluid.dynamic_viscosity:.6e} Pa·s")
            print(f"    - 动力黏度: {fluid.kinematic_viscosity:.6e} m²/s")

        if len(fluids) > 5:
            print(f"  ... 及其他 {len(fluids) - 5} 种流体")

        print("✓ 流体资料库测试通过")

    except Exception as e:
        print(f"✗ 流体资料库测试失败: {e}")
        return False

    # Test flow regime classification
    print("\n【测试 5】: 流动体制分类")
    print("-" * 60)

    test_y_plus_values = [0.5, 1.0, 5.0, 30.0, 100.0, 1000.0]

    try:
        print(f"{'Y+ 值':<10} {'流动体制':<20} {'描述':<40}")
        print("-" * 70)

        for y_plus in test_y_plus_values:
            regime = get_flow_regime(y_plus)
            print(f"{y_plus:<10.1f} {regime.value:<20} {regime.name:<40}")

        print("✓ 流动体制分类测试通过")

    except Exception as e:
        print(f"✗ 流动体制分类测试失败: {e}")
        return False

    # Test input validation
    print("\n【测试 6】: 输入验证")
    print("-" * 60)

    test_cases = [
        ("负黏度", {"y": 0.01, "u_star": 1.5, "nu": -1e-6}),
        ("零黏度", {"y": 0.01, "u_star": 1.5, "nu": 0}),
        ("负法向距离", {"y": -0.01, "u_star": 1.5, "nu": 1.004e-6}),
    ]

    validation_passed = 0

    for test_name, kwargs in test_cases:
        try:
            result = calculator.calculate(
                CalculationMethod.METHOD_1,
                kwargs.get("y", 0.01),
                u_star=kwargs.get("u_star", 1.5),
                nu=kwargs.get("nu", 1.004e-6),
            )
            print(f"⚠ {test_name}: 期望失败但通过了")
        except ValueError as e:
            print(f"✓ {test_name}: 正确捕获 - {str(e)[:40]}")
            validation_passed += 1

    if validation_passed == len(test_cases):
        print("✓ 输入验证测试通过")
    else:
        print("✗ 输入验证测试部分失败")
        return False

    print("\n" + "=" * 60)
    print("✓ 所有核心功能测试通过！")
    print("=" * 60)
    return True


if __name__ == "__main__":
    success = test_calculator()
    sys.exit(0 if success else 1)
