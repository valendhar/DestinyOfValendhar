"""Media: videos and screenshots.

To add a video: put NAME.mp4 and its still NAME.webp (16:9) in _builder/static/media/ and add a line at the TOP of VIDEOS. Keep each file well under
50 MB (GitHub refuses more than 100 MB), for example:
  ffmpeg -i film.mp4 -c:v libx264 -crf 23 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart NAME.mp4
Only publish a finished cut: the public repository keeps every version for good.

To add a screenshot: save it as _builder/images/originals/SHOT-01.png (02, 03 ...) and give it a caption in SHOTS.
"""
from html import escape

from components import section

# file name without ending, title, one line, length
VIDEOS = [
    ("wolfwood-teaser", ("Destiny of Valendhar: First Chapter Teaser", "Destiny of Valendhar: Teaser zum ersten Kapitel"),
     ("A paladin, a ranger and three wolves on a forest path. The wolves are not the worst of it.",
      "Eine Paladinin, eine Waldläuferin und drei Wölfe auf einem Waldweg. Die Wölfe sind nicht das Schlimmste."), ("1 min 15 s", "1 Min. 15 Sek.")),
]

# picture id, caption. A screenshot that is not there yet is left out.
SHOTS = []


def video(ctx, name, title, line, length):
    src = ctx.asset(f"assets/media/{name}")
    return (f'<figure class="film"><video controls playsinline preload="none" poster="{src}.webp" aria-label="{escape(ctx.t(*title))}">'
            f'<source src="{src}.mp4" type="video/mp4"><a href="{src}.mp4">{escape(ctx.t(*title))}</a></video>'
            f'<figcaption><h3>{escape(ctx.t(*title))}</h3><p>{escape(ctx.t(*line))}</p><span class="film-length">{ctx.t(*length)}</span></figcaption></figure>')


def media(ctx):
    t = ctx.t
    shots = [(i, t(*c)) for i, c in SHOTS if ctx.has(i)]
    pictures = ctx.gallery(shots, "gallery-2 gallery-169") if shots else (
        f'<p class="lede">{t("Screenshots from the game will be here as soon as Elmara is ready to be seen.", "Screenshots aus dem Spiel gibt es hier, sobald Elmara sich sehen lassen kann.")}</p>')
    return section(f"""<h2>{t("Videos", "Videos")}</h2>
<div class="films{" films-one" if len(VIDEOS) == 1 else ""}">{"".join(video(ctx, *v) for v in VIDEOS)}</div>
<h2 style="margin-top:88px">{t("Screenshots", "Screenshots")}</h2>
{pictures}""")


PAGES = {
    "media/index.html": dict(
        title=("Media", "Medien"), kicker=("Media", "Medien"),
        lede=("Videos and screenshots.", "Videos und Screenshots."),
        banner="KA-03", body=media),
}
