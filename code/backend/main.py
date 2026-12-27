"""Mount the module's routers on one FastAPI app (the platform's server.py does the same for every module)."""
from fastapi import FastAPI

import book1  # noqa: E402
import book2  # noqa: E402
import card1  # noqa: E402
import cardmove  # noqa: E402
import cat1  # noqa: E402
import copy1  # noqa: E402
import design3  # noqa: E402
import designs  # noqa: E402
import drm1  # noqa: E402
import families  # noqa: E402
import fit  # noqa: E402
import fix1  # noqa: E402
import fm1  # noqa: E402
import gal1  # noqa: E402
import hj1  # noqa: E402
import hj2  # noqa: E402
import hj2b  # noqa: E402
import hj3  # noqa: E402
import hj4  # noqa: E402
import hrt1  # noqa: E402
import ind2  # noqa: E402
import ind4  # noqa: E402
import insp1  # noqa: E402
import insp2  # noqa: E402
import insp6  # noqa: E402
import live1  # noqa: E402
import lookfilm  # noqa: E402
import looks  # noqa: E402
import mas1  # noqa: E402
import media  # noqa: E402
import meet3  # noqa: E402
import meetings  # noqa: E402
import mod1  # noqa: E402
import moods  # noqa: E402
import note1  # noqa: E402
import note2  # noqa: E402
import packages  # noqa: E402
import paid_ai  # noqa: E402
import pat1  # noqa: E402
import pdf1  # noqa: E402
import pdf2  # noqa: E402
import pictures  # noqa: E402
import pinterest_src  # noqa: E402
import pool1  # noqa: E402
import pre4  # noqa: E402
import pre5  # noqa: E402
import pres2  # noqa: E402
import pres3  # noqa: E402
import pres4  # noqa: E402
import present2  # noqa: E402
import prod1  # noqa: E402
import public_site  # noqa: E402
import rights  # noqa: E402
import roomplan  # noqa: E402
import routes_calc  # noqa: E402
import routes_library  # noqa: E402
import routes_staff  # noqa: E402
import routes_studio  # noqa: E402
import selection  # noqa: E402
import selprice  # noqa: E402
import selreview  # noqa: E402
import share  # noqa: E402
import sim1  # noqa: E402
import sites  # noqa: E402
import societies  # noqa: E402
import spec1  # noqa: E402
import supa1  # noqa: E402
import vb1  # noqa: E402
import vb2  # noqa: E402
import vibe1  # noqa: E402
import vv1  # noqa: E402
import vvc1  # noqa: E402
import vvc2  # noqa: E402
import woa  # noqa: E402
import woa_lib1  # noqa: E402

app = FastAPI(title="vv-presentation-module")
for _r in [v for v in vars(book1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(book2).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(card1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(cardmove).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(cat1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(copy1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(design3).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(designs).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(drm1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(families).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(fit).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(fix1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(fm1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(gal1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(hj1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(hj2).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(hj2b).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(hj3).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(hj4).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(hrt1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(ind2).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(ind4).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(insp1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(insp2).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(insp6).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(live1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(lookfilm).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(looks).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(mas1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(media).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(meet3).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(meetings).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(mod1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(moods).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(note1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(note2).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(packages).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(paid_ai).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(pat1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(pdf1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(pdf2).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(pictures).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(pinterest_src).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(pool1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(pre4).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(pre5).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(pres2).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(pres3).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(pres4).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(present2).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(prod1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(public_site).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(rights).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(roomplan).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(routes_calc).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(routes_library).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(routes_staff).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(routes_studio).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(selection).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(selprice).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(selreview).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(share).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(sim1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(sites).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(societies).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(spec1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(supa1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(vb1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(vb2).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(vibe1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(vv1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(vvc1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(vvc2).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(woa).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
for _r in [v for v in vars(woa_lib1).values() if type(v).__name__ == 'APIRouter']:
    app.include_router(_r)
