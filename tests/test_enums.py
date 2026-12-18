from maimai_py import Version, current_version, current_version_jp, plate_to_version
from maimai_py.enums import all_versions
from maimai_py.enums import divingfish_to_version


def test_cn_circle_2027_uses_base_version_mapping():
    """国服 2027 合并两代：牌字与 DivingFish 源名都归一到 CiRCLE 26000。"""
    assert current_version is Version.MAIMAI_DX_CIRCLE
    assert plate_to_version["丸"] is Version.MAIMAI_DX_CIRCLE
    assert plate_to_version["回"] is Version.MAIMAI_DX_CIRCLE
    assert divingfish_to_version["maimai でらっくす CiRCLE PLUS"] is Version.MAIMAI_DX_CIRCLE


def test_b15_uses_previous_nominal_version():
    """国服 2027 的 B15 从 2026 起；日服 MAGiCAL 从 CiRCLE PLUS 起。"""
    assert all_versions[all_versions.index(current_version) - 1] is Version.MAIMAI_DX_PRISM_PLUS
    assert all_versions[all_versions.index(current_version_jp) - 1] is Version.MAIMAI_DX_CIRCLE_PLUS
