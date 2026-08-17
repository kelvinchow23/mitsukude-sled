# mitsukude-sled

A 3D-printable table saw sled for cutting **mitsukude** (三つ組手) — the triangular base grid that most kumiko patterns are built on.

| The sled | What it makes |
|---|---|
| ![Printed sled on the saw](images/just-mitsukude-sled.jpg) | ![Finished mitsukude lattice](images/final-mitsukude.jpg) |

## Why

Mitsukude jigs already exist — as plans, as finished jigs for sale, as build videos. All of them assume you can already cut an accurate angled fence on a table saw. That's a chicken-and-egg problem: the jig you need to start doing precise work is itself a precise woodworking project.

I built mine the traditional way first, following YouTube plans. Then I modelled it in Fusion and printed it. **The printed one cuts the same.** Print four parts, bolt on a pair of off-the-shelf miter bars, and you're cutting kumiko the same day.

![The original wooden sled next to the printed one](images/old-sled-vs-new-sled.jpg)

*Left: the sled I built from plans. Right: the printed one that replaced it. They cut the same.*

The other reason: **you will wreck it eventually.** Raise the blade too high, let something shift, cut into the fence at the wrong angle — it happens, and on a wooden jig that means building the whole thing again. Here you reprint the one part you ruined overnight. That changes how you use it. You'll experiment more when a mistake costs you filament instead of a weekend.

## What mitsukude is

A triangular lattice — three strip directions at 60°, forming equilateral triangles. It's the *jigumi*, the base grid under asa-no-ha, kawari-asa-no-ha, goma-gara and the rest of the hexagonal family. Everything else is decorative infill dropped into those triangles.

![Lattice geometry](images/lattice.svg)

Two piece types, and here's the whole trick — **the joint splits the stock into thirds.** That's the "three" in 三つ組手.

| | Cuts | Where |
|---|---|---|
| **Piece A** — the straight strips | 2 × **T/3** deep | One on each face. Flip the strip between cuts. The middle third runs through unbroken. |
| **Piece B** — the diagonals | **2T/3** then **T/3** | Both on the **same** face, one per fence. No flip. The two cuts **adjoin** — they share a wall and leave one opening with a stepped floor, not two separate pockets. |

![Piece A](images/piece-a.svg)

![Piece B](images/piece-b.svg)

![Cut strips](images/mitsukude-strips.jpg)

*What you're aiming for — cut strips ready to assemble.*

**Watch it happen:** [cutting Piece A](images/cuting-strip-A.mp4) · [cutting Piece B](images/cutting-strip-B.mp4)

<!-- TODO: GitHub won't play repo-hosted mp4 inline — these render as download links, and the
     Piece B file is over GitHub's 100 MB hard limit so it won't push at all without LFS.
     Compress both, or host them and swap these for real links. See the note in Files. -->

<!-- IMAGE: close-up of a cut Piece B, edge on — the one you showed me. The step is hard to
     picture from a drawing and obvious in a photo. Most useful image you could add. -->

Every piece needs two cuts, and **lining up the second cut is the part you learn by feel.** Expect the first strip or two to be scrap. See [Troubleshooting](#troubleshooting) at the bottom — most of it is alignment, not the jig.

## Stock

**Mill your strips to the width of your saw kerf.** Each cut is a single pass, so the slot is exactly one kerf wide and the mating strip has to fit it. A standard table saw blade cuts **1/8" (3.2 mm)**, so that's your strip width.

Measure your own kerf rather than trusting the box — cut a slot in scrap and put calipers on it. A thin-kerf blade will want narrower stock.

Then **thickness the whole batch in one session at one setting.** Every cut here is a fraction of thickness, so variation between strips shows up as a visibly uneven grid. Target ±0.05 mm. This is the step people skip and then blame the jig for.

## Print

Four parts. PETG recommended (PLA works but creeps under bolt load and softens in a hot shop). 4+ walls, 30%+ infill, 5 solid top/bottom layers.

| Part | Qty |
|---|---|
| `CAD/mitsuke-main-body-v1.stl` | 1 |
| `CAD/mitsuke-adjustable-fence-v1.stl` | 1 |
| `CAD/mitsuke-t-track-v1.stl` | 2 |

Print flat faces on the bed — any surface that references the stock or the saw table should be a bed-contact or top face, never a stepped side wall. **Turn on elephant's-foot compensation.** A 0.2 mm bulge at the base of a reference edge is enough to throw the grid off across a full panel.

The T-tracks are separate parts so the T-slot profile prints cleanly without bridging over the slot lips. They can be modelled into the main body if your printer handles it — you just lose the ability to swap a worn track.

## Hardware

| Item | Qty | For | Link |
|---|---|---|---|
| M6 × 35 hammer-head bolts + nuts | 2 | Clamping the fence into the T-tracks | [link](https://www.amazon.ca/dp/B0C14M432J) |
| M4 × 10 flat head screws | 8 | Tracks → body | [link](https://www.amazon.ca/dp/B0BYXT39S2) |
| M4 heat-set inserts | 8 | Threads for the above | [link](https://www.amazon.ca/dp/B0CS6XGMFD) |
| M6 × 10 button head screws | 8 | Miter bars → body | [link](https://www.amazon.ca/dp/B0D7W3ZCZZ) |
| 300 mm adjustable miter bars | 2 | Riding the slots | [link](https://www.amazon.ca/dp/B0DD6ZD6ZD) |

**~$<!-- TODO --> CAD total.** <!-- TODO: fill this in — it's the whole argument for the repo -->

The screws and inserts come as assortment kits; you'll use 8 of each and have plenty spare. Links are what I used — the **spec** is what matters, since Amazon listings die. Any fastener shop has these.

**The miter bars are bought, not printed, on purpose.** A printed bar can't hold tolerance over 300 mm, and slop in the bar makes repeatable cuts impossible no matter how good the rest of the jig is. The adjustable ones take up slot slop with expansion screws, which also means you don't need a slot-width parameter.

## Assemble

1. **Heat-set the 8 M4 inserts** into the main body at ~200 °C. Straight down, slow, flush. A crooked insert misaligns its track permanently.
2. **Mount the two T-tracks** with the M4 × 10 flat heads. Start all four screws before tightening any. Heads must sit **flush or below** — anything proud snags stock. Slide a hammer-head bolt the full length of each track before moving on.
3. **Bolt the miter bars** on with the M6 × 10 button heads. Loose first, drop into the slots, square the body to the blade, then tighten centre-out and **re-check** — plastic moves under torque.
4. **Take up the slot slop** with the bars' expansion screws. Full travel with one finger, zero lateral play, no binding anywhere. Binding is worse than a whisper of slop. Wax the slots, re-check after the first session.
5. **Cut the zero-clearance kerf** by raising the blade up through the body. Once only. That slot is your reference and it's exact only for the blade that cut it — write the kerf on the sled.
6. **Fit the fence** with the two hammer-head bolts. Tighten both evenly; uneven torque skews it.

### Fitting a different saw

One user parameter sets the sled's position relative to the blade — **`rightSledtoSawCentre`, currently 151 mm** <!-- TODO: confirm exact spelling, it's truncated in the screenshot -->. It's the distance from the right edge of the sled to the saw centre. Change it in **Modify → Change Parameters**, re-export the STL, print.

![Changing the parameter in Fusion](images/fusion-change-parameter.png)

Designed around a DeWalt 10" contractor saw with 3/4" × 3/8" slots. Everything else is fixed — if you want more of it parametric, open an issue and say what saw you have.

## Dial it in

Set blade height by cutting scrap and measuring, not by the saw's scale. For Piece A, cut T/3 from both faces on a test strip and measure the remaining web with calipers — it should be T/3. That web and the tongue on Piece B have to match; if they do, you're dialled in.

Verify the fence angles by **cutting, not measuring**. Assemble one triangle out of test pieces. If it closes clean, the angle's right. If there's a wedge-shaped gap, the fence is off by roughly the gap divided by six — protractors don't resolve that at this scale.

## Files

| | |
|---|---|
| `CAD/*.stl` | Print-ready meshes |
| `CAD/mitsuki-table-saw-sled-v1.step` | STEP — for any CAD package |
| `CAD/mitsuke-table-saw-sled-v1.f3d` | Fusion source, parametric |
| `images/` | Photos, videos, and `make_diagrams.py` which generates the SVGs above |

## Credits

I didn't invent any of this. I learned the joint from other people's work, built their jig, and then modelled a printable version of it. If you want to go deeper than this repo goes, start here:

- **[How to Create Kumiko at the Table Saw](https://www.finewoodworking.com/2019/02/05/how-to-create-kumiko-at-the-tablesaw)** — Mike Farrington, *Fine Woodworking*. The clearest write-up of the table saw approach: equilateral-triangle gridwork, "smart jigs," and the planing jigs that get strips to uniform thickness — which is the part everyone underestimates.
- **[Sled design walkthrough](https://www.youtube.com/watch?v=PshGEJyDF8w)** — <!-- TODO: channel name -->. Good build video for the sled itself.

<!-- TODO: add anything else you actually used — other channels, Desmond King's books,
     paid plans. If someone sells a jig you learned from, link it and say it's worth
     buying. This repo gives one away; naming the people you took it from is the least
     it can do. -->

## License

[MIT](LICENSE). Use it, sell prints of it, modify it. Keep the copyright notice.

## Safety

This is a jig for a table saw, printed in plastic of unknown strength, holding small workpieces near a spinning blade. The MIT licence's **NO WARRANTY** clause is not boilerplate here.

Inspect prints for delamination before every session — plastic fails suddenly. Use a hold-down and a push stick; never put fingers in the blade path. Kumiko offcuts are small and they get thrown, so wear eye protection. Test every setting on scrap. Your saw, your setup, your hands.

---

# Troubleshooting

Most problems here are **alignment**, not the jig.

## Aligning the second cut

Every piece needs two cuts, and the second has to land in the right place relative to the first. No stop block gets this right for you — it's trial and error, and it's the actual skill in using this sled. **Expect to waste the first strip or two.** After that it clicks.

**Just look down before the second cut.** Line the blade up with the first cut by eye, from directly above. Crude, and the best method I've found.

I glued a mirror to my sled thinking it would help sight the alignment. It's still on there. I don't use it — looking straight down was easier and faster. Try it if you want, and if it works better for you than it did for me, [say so](../../issues).

### Batching — works for the first cut, not the second

Taping several strips together and running them as a bundle speeds the **first** cut up a lot.

For the **second** cut, do them one at a time. Batching the alignment cut gives noticeably worse quality — small differences between strips compound, and you can't sight the alignment on a stack the way you can on a single strip.

So: batch the first cut, single-file the second.

**I haven't found a faster way to do the alignment cut.** If you have one, [open an issue](../../issues) — I'd like to know. Stop block off a reference cut? Indexing pin? Optical guide? Anything that lets you batch the second cut without losing quality.

## Cuts and joints

| Symptom | Likely cause | Fix |
|---|---|---|
| Second cut doesn't line up | Alignment by eye — normal early on | Sight straight down. Burn a couple of strips learning it. |
| Batched pieces inconsistent | You batched the *second* cut | Batch the first cut only. Alignment cuts individually. |
| Joint won't seat / needs force | Slot narrower than the mating strip | Your strips are wider than your kerf. Re-measure both with calipers. |
| Joint loose, grid racks | Slot wider than the mating strip | Strips milled undersize, or you cut the slot with a wider blade than you milled for. |
| Piece A web isn't a clean third | Blade height off | Cut T/3 from both faces on scrap, measure the web. Must equal T/3 *and* match Piece B's tongue. |
| Piece B's two cuts don't step | Blade height not changed between fences | B needs two heights — 2T/3 then T/3 — both on the same face. Don't flip it. |
| Gap or ledge between B's two cuts | The two cuts didn't adjoin | They're meant to share a wall and form one opening. If there's uncut material between them, the second cut landed too far over. |
| Fuzz / torn fibres at the shallow cut | Normal on the shallow pass — short grain, little support | Sharp fine-tooth blade and a backer help. A light pass with a chisel or knife cleans it. Don't sand it — you'll round the shoulder and lose the fit. |
| Grid closes one end, gaps at the other | Cumulative pitch drift | Measure across ten nodes, not one. |
| Triangles won't close — wedge gap | Fence angle off | Assemble a test ring of six. Error per joint ≈ total gap ÷ 6. |
| Tearout on cut exit | No backer, or dull blade | Sacrificial backer strip. Sharp blade, slow feed. |
| Fuzzy or torn cut walls | Blade too coarse | Fine crosscut blade, 60–80 T. |
| Strips split during assembly | Joints too tight, or grain runout | Loosen the fit rather than forcing. Kumiko wants straight, quartersawn, defect-free grain. |
| Strips vary between batches | Stock not thicknessed together | Whole batch, one session, one setting. ±0.05 mm. |

## The jig

| Symptom | Likely cause | Fix |
|---|---|---|
| Sled binds in the slot | Expansion screws too tight, or debris | Back off the screw nearest the bind. Clean and wax the slot. |
| Sled rattles / inconsistent cuts | Expansion screws backed off | Re-set them. New bars settle — expect to redo this once. |
| Fence slips mid-cut | Hammer-head bolts not seated | Both heads turned 90° and locked in the slot, then torque evenly. |
| Fence binds partway along a track | Rough printed T-slot, or a proud screw head | Test-slide a bolt full length. Deepen countersinks; reprint the track if the slot itself is rough. |
| M4 screw spins forever | Heat-set insert pulled out | Re-heat, seat deeper, cool fully before loading. |
| Sled base rocks | Warped print | Reprint with a brim. Don't shim a warped reference surface. |
| Fence flexes under hand pressure | Too few walls / low infill | Reprint at 4+ walls, 30%+ infill. |
| Accuracy drifted after a few sessions | Plastic creep or bolts loosened | Re-square and re-torque. PLA in a hot shop → reprint in PETG. |
| Part cracked at a bolt hole | Delamination or over-torque | Reprint. Don't run a cracked part on a saw. |
| You cut into the sled itself | Blade too high, or fence shifted | Reprint that part. This is the upside of plastic — it's an evening, not a weekend. |

## When you're properly stuck

Cut **one** piece and measure the actual cut depth, width and angle with calipers. Compare against the design values. That isolates whether the problem is the print, the setup, or the stock — instead of guessing across three variables at once.

Then [open an issue](../../issues) with: a photo of the joint, your blade kerf, stock thickness and width, printer/material/walls/infill, and your saw model.
