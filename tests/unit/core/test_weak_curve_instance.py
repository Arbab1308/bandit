from bandit.core import config as b_config
from bandit.core import manager as b_manager


def test_weak_curve_passed_as_an_instance_is_reported(tmp_path):
    code = tmp_path / "ec_key.py"
    code.write_text(
        "from cryptography.hazmat.primitives.asymmetric import ec\n"
        "ec.generate_private_key(ec.SECP192R1())\n"
        "ec.generate_private_key(curve=ec.SECT163K1())\n"
        "ec.generate_private_key(ec.SECP384R1())\n"
    )
    manager = b_manager.BanditManager(b_config.BanditConfig(), "file")
    manager.discover_files([str(code)])
    manager.run_tests()

    assert [i.lineno for i in manager.get_issue_list() if i.test_id == "B505"] == [2, 3]
