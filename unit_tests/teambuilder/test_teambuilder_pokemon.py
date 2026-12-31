import pytest

from poke_env.teambuilder import TeambuilderPokemon


def test_teambuilder_pokemon_formatting():
    tp = TeambuilderPokemon(
        nickname="testy",
        species="Dragonair",
        item="choiceband",
        ability="shedskin",
        moves=["tackle", "watergun", "hiddenpower"],
        nature="Adamant",
        evs=[0] * 6,
        gender="M",
        ivs=[31] * 6,
        shiny=True,
        level=84,
        happiness=134,
        hiddenpowertype="water",
        gmax=True,
    )
    assert (
        tp.packed
        == "testy|dragonair|choiceband|shedskin|tackle,watergun,hiddenpower|Adamant||M|\
|S|84|134,water,,G"
    )

    assert (
        str(tp)
        == "testy|dragonair|choiceband|shedskin|tackle,watergun,hiddenpower|Adamant"
        "||M||S|84|134,water,,G"
    )
    assert (
        repr(tp)
        == "testy|dragonair|choiceband|shedskin|tackle,watergun,hiddenpower|Adamant||M"
        "||S|84|134,water,,G"
    )


def test_teambuilder_pokemon_from_packed(packed_format_teams):
    for _, teams in packed_format_teams.items():
        for team in teams:
            for packed_mon in team.split("]"):
                assert TeambuilderPokemon.from_packed(packed_mon).packed == packed_mon


def test_teambuilder_pokemon_from_showdown(showdown_format_teams, packed_format_teams):
    for format_, teams in showdown_format_teams.items():
        for showdown_team, packed_team in zip(
            showdown_format_teams[format_], packed_format_teams[format_]
        ):
            showdown_mons = showdown_team.split("\n\n")
            packed_mons = packed_team.split("]")

            for showdown_mon, packed_mon in zip(showdown_mons, packed_mons):
                assert (
                    TeambuilderPokemon.from_showdown(showdown_mon).packed == packed_mon
                )


def _packed_with_endstring(endstring):
    return "Pikachu||lightball|static|thunderbolt|timid|||||50|" + endstring


def test_teambuilder_pokemon_from_packed_issue_993_repro():
    mon = TeambuilderPokemon.from_packed(
        "Pikachu||lightball|static|thunderbolt|timid|||||50|"
        "200,ice,cherishball,G,10,"
    )
    assert mon.happiness == 200
    assert mon.hiddenpowertype == "ice"
    assert mon.gmax is True
    assert mon.tera_type is None


def test_teambuilder_pokemon_from_packed_combined_endstring_fields():
    mon = TeambuilderPokemon.from_packed(
        _packed_with_endstring("200,ice,cherishball,G,10,fire")
    )
    assert mon.happiness == 200
    assert mon.hiddenpowertype == "ice"
    assert mon.gmax is True
    assert mon.tera_type == "fire"


@pytest.mark.parametrize(
    "endstring,happiness,hiddenpowertype,gmax,tera_type",
    [
        ("", None, None, False, None),
        ("200", 200, None, False, None),
        (",ice,", None, "ice", False, None),
        (",,,G", None, None, True, None),
        (",,,,,fire", None, None, False, "fire"),
        # Shapes emitted by packed_endstring:
        (",ice,,G", None, "ice", True, None),
        ("200,ice,,G", 200, "ice", True, None),
        (",ice,,,,fire", None, "ice", False, "fire"),
        ("200,ice,,,,fire", 200, "ice", False, "fire"),
        # Dynamax level (index 4) must not leak into hp/tera fields:
        ("200,ice,cherishball,,10,", 200, "ice", False, None),
        ("200,ice,cherishball,,10,steel", 200, "ice", False, "steel"),
    ],
)
def test_teambuilder_pokemon_from_packed_endstring_positions(
    endstring, happiness, hiddenpowertype, gmax, tera_type
):
    mon = TeambuilderPokemon.from_packed(_packed_with_endstring(endstring))
    assert mon.happiness == happiness
    assert mon.hiddenpowertype == hiddenpowertype
    assert mon.gmax is gmax
    assert mon.tera_type == tera_type


@pytest.mark.parametrize(
    "kwargs",
    [
        {},
        {"happiness": 200},
        {"hiddenpowertype": "ice"},
        {"happiness": 200, "hiddenpowertype": "ice"},
        {"gmax": True},
        {"hiddenpowertype": "ice", "gmax": True},
        {"happiness": 134, "hiddenpowertype": "water", "gmax": True},
        {"tera_type": "fire"},
        {"happiness": 200, "tera_type": "fire"},
        {"hiddenpowertype": "ice", "tera_type": "fire"},
        {"gmax": True, "tera_type": "fire"},
        {"happiness": 200, "hiddenpowertype": "ice", "gmax": True, "tera_type": "fire"},
    ],
)
def test_teambuilder_pokemon_packed_roundtrip_endstring(kwargs):
    original = TeambuilderPokemon(
        species="Pikachu",
        item="lightball",
        ability="static",
        moves=["thunderbolt"],
        nature="Timid",
        level=50,
        **kwargs,
    )
    parsed = TeambuilderPokemon.from_packed(original.packed)
    assert parsed.packed == original.packed
    assert parsed.happiness == kwargs.get("happiness")
    assert parsed.hiddenpowertype == kwargs.get("hiddenpowertype")
    assert parsed.gmax is bool(kwargs.get("gmax"))
    assert parsed.tera_type == kwargs.get("tera_type")
