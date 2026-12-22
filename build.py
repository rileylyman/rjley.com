from typing import List
import dataclasses
import pathlib
import enum


class Category(enum.Enum):
    SOLO = 0
    GROUP = 1
    MISC = 2


@dataclasses.dataclass
class PageInfo:
    name: str
    image_name: str

    tagline: str
    long_desc: str

    type: str
    role: str
    itch_link: str
    object_fit: str

    category: Category


pages: List[PageInfo] = [
    PageInfo(
        "Solace",
        "solace",
        "Explore a dying world in this atmospheric 2D puzzle-platforming adventure.",
        """
blah blah blah
        """,
        'Winner, <a href="https://itch.io/jam/thatgamejam01/rate/4164806">That Game Jam #01</a>.',
        "Programmer, Designer, Sound Designer, Tech Artist.",
        "https://davidli.itch.io/solace",
        "fill",
        Category.GROUP,
    ),
    PageInfo(
        "Deeptower",
        "deeptower",
        "Boot up a lost RPG from the 90's in this dungeon-crawling meta-narrative ARG.",
        """
blah blah blah
        """,
        "MFA semester-long group project.",
        "Programmer, Designer, Tech Artist.",
        "https://jacollin.itch.io/deeptower",
        "fill",
        Category.GROUP,
    ),
    PageInfo(
        "Dungeons @ Work",
        "dungeons",
        "Fight your way up the corporate ladder in this deck-building roguelite.",
        """
blah blah blah
        """,
        'Top 2% <a href="https://itch.io/jam/gmtk-jam-2026/rate/4822026">GMTK Game Jam 2026</a>.',
        "Programmer, Designer.",
        "https://davidli.itch.io/dungeons-at-work",
        "fill",
        Category.GROUP,
    ),
    PageInfo(
        "Pelagius",
        "pelagius",
        "Unravel a mystery through a security camera interface.",
        """\
I think that Pelagius is a great example of my creative vision in the form of a solo project. 
From the beginning, I was committed to setting a strong mood layered with intrigue and a mystery 
that kept the player hooked, and I will argue that I was successful at both. 
I was also set on providing an “old-school” terminal interface, which I thought 
would really aid in the player’s sense of place. While the control scheme is slightly unintuitive, 
I spent a long time making sure that each UI action could be executed in multiple ways, 
paying particular attention to my own muscle memory. 
The result is an experience that, to me, feels complete and intentional. 
        """,
        "A prototype made in 1 week.",
        "",
        "https://rjley.itch.io/pelagius",
        "fill",
        Category.SOLO,
    ),
    PageInfo(
        "Bunny",
        "bunny",
        "Collect some goodies on the beach.",
        """\
blah blah blah
        """,
        "A private project made for a friend.",
        "",
        "https://rjley.itch.io/bunny",
        "fill",
        Category.SOLO,
    ),
    PageInfo(
        "Omni Sort",
        "omnisort",
        "Process ever increasing batches of data in this short incremental game.",
        """\
blah blah blah
        """,
        '<a href="https://bsky.app/profile/literallyaking.com/post/3mo74xslpj22v">Economics for Game Designers</a> final project.',
        "",
        "https://rjley.itch.io/omnisort",
        "fill",
        Category.SOLO,
    ),
    PageInfo(
        "Best Day Ever",
        "bestday",
        "Walk around a concert.",
        """\
blah blah blah
        """,
        "A prototype made in 1 week.",
        "",
        "https://rjley.itch.io/best-day-ever",
        "fill",
        Category.SOLO,
    ),
    PageInfo(
        "Heartdance",
        "heartdance",
        "Spin to the beat in this short rhythm game.",
        """\
blah blah blah
        """,
        "A solo project.",
        "",
        "https://rjley.itch.io/heartdance",
        "fill",
        Category.SOLO,
    ),
    PageInfo(
        "A Late Afternoon On The Farm",
        "latefarm",
        "Explore a farmstead on a late autumn afternoon.",
        """\
blah blah blah
        """,
        "A prototype made in 1 week.",
        "",
        "https://rjley.itch.io/a-late-afternoon-on-the-farm",
        "fill",
        Category.SOLO,
    ),
    PageInfo(
        "Marshmallows",
        "marshmallows",
        "Take a load off and roast a marshmallow in this cozy slice-of-life vignette.",
        """\
blah blah blah
        """,
        "A prototype made in 1 week.",
        "",
        "https://rjley.itch.io/marshmallows",
        "fill",
        Category.SOLO,
    ),
    PageInfo(
        "WeoGuessr",
        "weoguessr",
        "Explore a web of all English words.",
        """\
blah blah blah
        """,
        "A prototype made in 1 week.",
        "",
        "https://rjley.itch.io/weoguessr",
        "fill",
        Category.SOLO,
    ),
    PageInfo(
        "Map Quest",
        "mapquest",
        "Embark on a globetrotting quest to find your brother.",
        """\
blah blah blah
        """,
        "",
        "what?",
        "https://rjley.itch.io/mapquest",
        "fill",
        Category.SOLO,
    ),
]


def replace_templs_with_info(template: str, info: PageInfo) -> str:
    hack = template.replace('"$OBJECT_FIT$"', info.object_fit)
    splits = hack.split("$")
    for i in range(len(splits)):
        if i % 2 == 1:
            splits[i] = getattr(info, splits[i].lower())
    return "".join(splits)


def build_pages() -> None:
    templ = pathlib.Path("templates/page_template.html").read_text()
    for info in pages:
        pathlib.Path("pages/" + info.image_name + ".html").write_text(
            "<!-- AUTOGENERATED: DO NOT EDIT --> \n"
            + replace_templs_with_info(templ, info),
            "utf8",
        )


def build_index() -> None:
    index_templ = pathlib.Path("templates/index_template.html").read_text()

    index_split = index_templ.split("$")
    for i in range(len(index_split)):
        if i % 2 == 1:
            cat = Category[index_split[i]]
            index_split[i] = make_project_embeds(cat)
    pathlib.Path("index.html").write_text(
        "<!-- AUTOGENERATED: DO NOT EDIT --> \n" + "".join(index_split)
    )


def make_project_embeds(cat: Category) -> str:
    embed_templ = pathlib.Path("templates/page_embed_template.html").read_text()
    ret: List[str] = []
    for info in [p for p in pages if p.category == cat]:
        ret.append(replace_templs_with_info(embed_templ, info))
    return "\n".join(ret)


def main() -> None:
    build_pages()
    build_index()


if __name__ == "__main__":
    main()
