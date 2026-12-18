import dataclasses

import httpcore
import pytest

from maimai_py.enums import FCType, FSType, LevelIndex, RateType, SongType, Version
from maimai_py.exceptions import InvalidPlayerIdentifierError, TitleServerBlockedError, TitleServerNetworkError
from maimai_py.maimai import MaimaiClient
from maimai_py.models import PlayerIdentifier, Score, ScoreExtend
from maimai_py.providers import ArcadeProvider, DivingFishProvider, LXNSProvider, WechatProvider
from maimai_py.utils.page_parser import HTMLScore, wmdx_html2record, wmdx_html2score


@pytest.mark.asyncio
async def test_b50_split_uses_previous_nominal_version(monkeypatch):
    """国服 2027 的 B15 包含 2026，而不是要求版本 ≥ CiRCLE 26000。"""
    from maimai_py.maimai import MaimaiScores

    versions = {1: 25000, 2: 25500, 3: 26000}

    class FakeCache:
        async def get(self, _key, namespace):
            assert namespace == "songs"
            return {f"{song_id} {SongType.DX} {LevelIndex.MASTER}": version for song_id, version in versions.items()}

    class FakeClient:
        _cache = FakeCache()

        async def songs(self):
            return None

    scores = [
        Score(
            id=song_id,
            level="13",
            level_index=LevelIndex.MASTER,
            achievements=100.0,
            fc=None,
            fs=None,
            dx_score=2000,
            dx_rating=dx_rating,
            play_count=None,
            play_time=None,
            rate=RateType.SSS,
            type=SongType.DX,
        )
        for song_id, dx_rating in ((1, 100), (2, 250), (3, 300))
    ]

    async def fake_extended(input_scores, _songs):
        return [
            ScoreExtend(
                **dataclasses.asdict(score),
                title=f"s{score.id}",
                level_value=13.0,
                level_dx_score=3000,
                dx_star=None,
                version=versions[score.id],
            )
            for score in input_scores
        ]

    monkeypatch.setattr(MaimaiScores, "_get_extended", fake_extended)
    bests = await MaimaiScores(FakeClient()).configure(scores, b50_only=True)

    assert [score.version for score in bests.scores_b35] == [25000]
    assert [score.version for score in bests.scores_b15] == [26000, 25500]


@pytest.mark.asyncio(scope="session")
async def test_scores_fetching_lxns(maimai: MaimaiClient, lxns: LXNSProvider, lxns_player: PlayerIdentifier):
    my_scores = await maimai.scores(lxns_player, provider=lxns)
    assert my_scores.rating_b35 > 10000
    score = my_scores.by_song(1231, level_index=LevelIndex.MASTER)[0]
    assert score.dx_rating >= 308 if score.dx_rating else True  # 生命不詳 MASTER SSS+
    assert Version.from_value(score.version) == Version.MAIMAI_DX_UNIVERSE
    assert score.dx_star >= 1 if score.dx_star else True
    assert score.version >= 22000

    bests = await maimai.bests(PlayerIdentifier(friend_code=664994421382429), provider=lxns)
    assert my_scores.rating == bests.rating

    bests_fallback = await maimai.bests(lxns_player, provider=lxns)
    assert my_scores.rating == bests_fallback.rating
    assert len(bests_fallback.scores_b35) <= 35

    preview = await maimai.minfo(1231, PlayerIdentifier(friend_code=664994421382429), provider=lxns)
    assert preview is not None
    assert all((score.id % 10000) == preview.song.id for score in preview.scores)

    for song, diff, score in await my_scores.get_mapping():
        assert song.id == (score.id % 10000) and diff.type == score.type and diff.level_index == score.level_index


@pytest.mark.asyncio(scope="session")
async def test_scores_fetching_divingfish(
    maimai: MaimaiClient, divingfish: DivingFishProvider, divingfish_player: PlayerIdentifier
):
    my_scores = await maimai.scores(PlayerIdentifier(username="turou"), provider=divingfish)
    assert my_scores.rating_b35 > 10000
    score = my_scores.by_song(1231, level_index=LevelIndex.MASTER)[0]
    assert score.dx_rating >= 308 if score.dx_rating else True  # 生命不詳 MASTER SSS+

    bests = await maimai.bests(divingfish_player, provider=divingfish)
    assert my_scores.rating == bests.rating
    assert len(bests.scores_b15) <= 15

    preview = await maimai.minfo("1231", PlayerIdentifier(username="turou"), provider=divingfish)
    assert preview is not None
    assert all((score.id % 10000) == preview.song.id for score in preview.scores)


@pytest.mark.asyncio(scope="session")
async def test_scores_fetching_arcade(maimai: MaimaiClient, arcade: ArcadeProvider, arcade_player: PlayerIdentifier):
    try:
        scores = await maimai.scores(arcade_player, provider=arcade)
        assert scores.rating > 2000
    except (
        TitleServerBlockedError,
        TitleServerNetworkError,
        httpcore.NetworkError,
        httpcore.TimeoutException,
        httpcore.ReadError,
    ):
        pytest.skip("Connection error, skipping the test.")
    except InvalidPlayerIdentifierError:
        pytest.skip("No credentials provided for ArcadeProvider, skipping the test.")


@pytest.mark.asyncio(scope="session")
async def test_plate_fetching(maimai: MaimaiClient, lxns: LXNSProvider):
    my_plate = await maimai.plates(PlayerIdentifier(friend_code=664994421382429), "桃将", provider=lxns)
    cleared_obj = [obj for obj in await my_plate.get_cleared() if obj.song.id == 411]
    assert len(cleared_obj) == 1 and LevelIndex.MASTER in cleared_obj[0].levels
    assert await my_plate.count_cleared() + await my_plate.count_remained() == await my_plate.count_all()


@pytest.mark.asyncio(scope="session")
async def test_scores_updating_lxns(maimai: MaimaiClient, lxns: LXNSProvider, lxns_player: PlayerIdentifier):
    scores = [
        Score(
            id=1484,
            level="13+",
            level_index=LevelIndex.MASTER,
            achievements=97.5000,
            fc=FCType.FC,
            fs=FSType.FS,
            dx_score=2500,
            dx_rating=280.0,
            play_count=1,
            play_time=None,
            rate=RateType.S,
            type=SongType.STANDARD,
        )
    ]
    await maimai.updates(PlayerIdentifier(friend_code=664994421382429), scores, provider=lxns)
    await maimai.updates(lxns_player, scores, provider=lxns)


@pytest.mark.asyncio(scope="session")
async def test_scores_updating_divingfish(
    maimai: MaimaiClient, divingfish: DivingFishProvider, divingfish_player: PlayerIdentifier
):
    scores = []
    await maimai.updates(divingfish_player, scores, provider=divingfish)


@pytest.mark.asyncio(scope="session")
async def test_scores_wechat():
    with open("./tests/sample_data/scores.html", "r", encoding="utf-8") as file:
        html_scores = wmdx_html2score(file.read())
        assert len(html_scores) == 8

        score1 = next(s for s in html_scores if s.title == "花となれ")
        assert score1.achievements == 101.0000 and score1.fc == "app" and score1.fs == "sync" and score1.rate == "sssp"
        assert score1.level == "8+" and score1.level_index == 2 and score1.type == "DX" and score1.dx_score == 752
        score2 = next(s for s in html_scores if s.title == "\u3000")  # corner case：如月车站
        assert score2.achievements == 100.8750 and score2.fc == "ap" and score2.fs == "sync" and score2.rate == "sssp"
        score3 = next(s for s in html_scores if s.title == "シックスプラン")
        assert score3.achievements == 99.9338 and score3.fc == "fcp" and score3.fs == "fs" and score3.rate == "ssp"
        score4 = next(s for s in html_scores if s.title == "Cyaegha")
        assert score4.achievements == 97.0887 and score4.fc == "" and score4.fs == "" and score4.rate == "s"
        score5 = next(s for s in html_scores if s.title == "maimaiちゃんのテーマ")
        assert score5.achievements == 98.1502 and score5.fc == "fc" and score5.fs == "fsp" and score5.rate == "sp"
        assert score5.type == "SD" and score5.dx_score == 557 and score5.level == "9"  # 测一个标谱的type
        score6 = next(s for s in html_scores if s.title == "STARTLINER")
        assert score6.achievements == 100.1990 and score6.fc == "fcp" and score6.fs == "fdx" and score6.rate == "sss"
        score7 = next(s for s in html_scores if s.title == "Limits")
        assert score7.achievements == 99.3390 and score7.fc == "" and score7.fs == "sync" and score7.rate == "ss"
        score8 = next(s for s in html_scores if s.title == "ロストワンの号哭")
        assert score8.achievements == 90.4090 and score8.fc == "" and score8.fs == "sync" and score8.rate == "aa"


@pytest.mark.asyncio(scope="session")
async def test_wechat_score_rating_includes_ap_bonus():
    class Difficulty:
        level = "14"
        level_value = 14.0

    class Difficulties:
        dx = (object(),)
        standard = ()

    class Song:
        id = 1
        difficulties = Difficulties()

        def get_difficulty(self, song_type, level_index):
            return Difficulty()

    class Songs:
        async def by_title(self, title):
            return Song()

    html_score = HTMLScore(
        title="test",
        level="14",
        level_index=3,
        type="DX",
        achievements=100.5,
        dx_score=1000,
        play_time=None,
        rate="sssp",
        fc="ap",
        fs="",
        ds=0,
    )
    score = await WechatProvider._deser_score(html_score, Songs())
    assert score is not None and score.fc == FCType.AP and score.dx_rating == 316


@pytest.mark.asyncio(scope="session")
async def test_records_play_time_wechat():
    with open("./tests/sample_data/record.html", "r", encoding="utf-8") as file:
        html_scores = wmdx_html2record(file.read())
        assert len(html_scores) > 0
        assert all(score.play_time is not None for score in html_scores)
        s = html_scores[0]
        assert s.title == "Re:Unknown X" and s.achievements == 98.6484 and s.fc == "" and s.fs == "sync"


if __name__ == "__main__":
    pytest.main(["-q", "-x", "-p no:warnings", "-s", __file__])
