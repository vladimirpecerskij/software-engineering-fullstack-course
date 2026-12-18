"""Модуль 7 (Вадим Алджанов, гл. 10): Расчёт 3-летнего TCO (On-Premise vs Cloud)."""

def calculate_on_prem_tco(
    years: int,
    servers_capex: float,
    storage_and_net_capex: float,
    licenses_capex: float,
    datacenter_rack_per_year: float,
    power_cooling_per_year: float,
    admin_staff_per_year: float,
    support_pct_of_hw: float = 0.15,
) -> dict:
    total_capex = servers_capex + storage_and_net_capex + licenses_capex
    hw_support_per_year = (servers_capex + storage_and_net_capex) * support_pct_of_hw
    annual_opex = datacenter_rack_per_year + power_cooling_per_year + admin_staff_per_year + hw_support_per_year
    total_opex = annual_opex * years
    total_tco = total_capex + total_opex
    return {
        "model": "On-Premise",
        "capex": round(total_capex, 2),
        "opex_total": round(total_opex, 2),
        "tco_3y": round(total_tco, 2),
        "monthly_avg": round(total_tco / (years * 12), 2),
    }

def calculate_cloud_tco(
    years: int,
    compute_per_month: float,
    storage_and_traffic_per_month: float,
    managed_db_per_month: float,
    devops_ops_per_year: float,
    reserved_discount: float = 0.25,
) -> dict:
    monthly_infra = (compute_per_month + storage_and_traffic_per_month + managed_db_per_month) * (1 - reserved_discount)
    total_opex = (monthly_infra * 12 + devops_ops_per_year) * years
    return {
        "model": "Cloud (with Reserved Instances)",
        "capex": 0.0,
        "opex_total": round(total_opex, 2),
        "tco_3y": round(total_opex, 2),
        "monthly_avg": round(total_opex / (years * 12), 2),
    }

if __name__ == "__main__":
    on_prem = calculate_on_prem_tco(
        years=3,
        servers_capex=45_000,
        storage_and_net_capex=30_000,
        licenses_capex=20_000,
        datacenter_rack_per_year=12_000,
        power_cooling_per_year=6_000,
        admin_staff_per_year=36_000,
    )
    cloud = calculate_cloud_tco(
        years=3,
        compute_per_month=3_200,
        storage_and_traffic_per_month=900,
        managed_db_per_month=1_400,
        devops_ops_per_year=24_000,
    )

    print("=== Сравнение 3-летнего TCO ИТ-платформы ===")
    for res in (on_prem, cloud):
        print(
            f"{res['model']:32} | CAPEX: ${res['capex']:>9,.2f} | "
            f"OPEX (3г): ${res['opex_total']:>10,.2f} | Итого TCO: ${res['tco_3y']:>10,.2f} "
            f"(${res['monthly_avg']:,.2f}/мес)"
        )
