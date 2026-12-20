# ph2083-cyclotron-fixed-frequency-turn-spacing-at-deflector

Status: IN BAND on the final stem and figure: Sonnet 0 of 3, Opus 5.5 extra-high 0 of 2

## Local blind test (isolated folder, stem and figure only; Opus 5.5 at extra-high effort)

| Round | Stem | Opus 5.5 | Sonnet 5 | Opus without the image | Opus with the solution as a hint |
|---|---|---|---|---|---|
| 1 | first wording: 'the oscillator runs at one fixed frequency, which is qB/2 pi m'; figure label 'oscillator, fixed frequency' | xhigh: 1.1 mm, 1.1 mm, both right (60 s, 35 s): too easy | 1.6 mm x3, wrong | not run | not run |
| 2 (final) | final: 'the oscillator frequency is qB/2 pi m'; figure label 'oscillator' | xhigh: 1.6 mm, 1.6 mm, both wrong (19 s, 17 s) | 1.6 mm x3, wrong (about 10 s each) | not run | not run |
| 2, other wording | 'the oscillator is set to the cyclotron frequency of a proton in this field, qB/2 pi m'; same figure; not used | xhigh: 1.6 mm, 1.6 mm, both wrong (16 s, 14 s) | 1.6 mm x3, wrong | not run | not run |

Every wrong run puts each crossing of the gap at the peak of the voltage and gets 1.57 mm; one Opus run adds that the relativistic correction is only 0.3 %. In round 1 both Opus runs started from the word 'fixed', which stood in the stem and again in the figure label; round 2 states the same frequency without that word. Rounds 2 were screened at the same time, each once. Text pilots before the build (0.250 m, 20.0 kV, key 1.1 mm, tempting value 1.7 mm): Sonnet 0 of 2, Opus xhigh 0 of 2.

## Form settings

| Field | Value |
|---|---|
| Category | Physics |
| Subdomain | Gravitation, astrophysics, nuclear & particle (key gravitation_astro_nuclear_particle) |
| Raw subject | Accelerator physics (proton orbits in a classical cyclotron, spacing of the turns at the deflector) |
| Reasoning or knowledge (set by hand, not in the zip) | reasoning |
| Sources, "Where the answer comes from" (set by hand, not in the zip; the import may preselect Published source) | Original (the solution derives the answer from the question and its figure; it stands in no published source) |
| Image rights (set by hand, not in the zip) | I made it for this question |
| Modality | image_reference |
| Image reasoning pattern | image_quantitative_derivation |
| Image source | Python (Matplotlib), original labelled diagram |
| Answer format | exact_match |
| Answer precision | {"kind": "significant_figures", "digits": 2} |

![figure](image.png)

Why the image is necessary: The strength of the magnetic field, the amplitude of the voltage between the dees and the radius of the path at the deflector are printed only in the figure. Without them neither the energy of the protons at the deflector nor the energy that a turn adds can be found.

## Question

In the figure a small cyclotron for protons is laid out in plan. The magnetic field is uniform everywhere on the path of the protons, and its strength is printed in the figure. The oscillator frequency is $qB/2\pi m$, where $q$ and $m$ are the charge and the mass of a proton and $B$ is the field. The voltage between the two dees swings with the amplitude marked beside the oscillator, and the gap between the dees is very narrow. The protons leave the source at the centre with very little energy, and they make their first crossing of the gap at a moment when the voltage is at its peak. A deflector takes the protons out when their path has grown to the radius printed beside the deflector.

Find how far apart the last two turns of the path lie at the place where the protons reach the deflector. Answer in millimetres, and let only two significant digits stand.

## Answer

1.1 mm  (also accepted: 1.1e-3 m, 0.11 cm, 1.11 mm)

## Solution

Step 1: Read the figure and find the energy at the deflector. The figure gives $B = 1.00\ \mathrm{T}$, the amplitude $V_0 = 18.0\ \mathrm{kV}$ of the voltage between the dees and the radius $R = 0.240\ \mathrm{m}$ of the path at the deflector. The momentum there is $p = qBR$, so $pc = 71.95\ \mathrm{MeV}$, and with $mc^{2} = 938.27\ \mathrm{MeV}$ the kinetic energy is $T = \sqrt{(pc)^{2} + (mc^{2})^{2}} - mc^{2} = 2.755\ \mathrm{MeV}$. The protons are slow, $T/mc^{2} = 0.0029$.

Step 2: Count the crossings. One crossing of the gap adds $qV_0 = 18.0\ \mathrm{keV}$ at most, so a proton crosses the gap more than 150 times, in about 80 turns, on its way to the deflector.

Step 3: The protons do not stay in step with the oscillator. Half a period of the oscillator lasts $\pi m/qB$. A proton of kinetic energy $T$ takes $\pi\gamma m/qB$ over half a turn, with $\gamma = 1 + T/mc^{2}$, since the field is uniform. At each half turn the proton so falls behind the voltage by the phase $\pi T/mc^{2}$. Near the deflector this is $0.53^\circ$ in one half turn, which looks like nothing, but it adds up over some 160 crossings. With a mean of about half the final value the sum is of the order of $160\times0.26^\circ\approx 40^\circ$, and it cannot be dropped.

Step 4: Follow the lag. Let $n$ count the crossings and let $\varphi$ be the lag of a crossing behind the peak of the voltage. Then $\dfrac{d\varphi}{dn} = \dfrac{\pi T}{mc^{2}}$ and $\dfrac{dT}{dn} = qV_0\cos\varphi$. Dividing one by the other gives $\cos\varphi\,d\varphi = \dfrac{\pi\,T\,dT}{qV_0\,mc^{2}}$. The first crossing is made at the peak with very little energy, so $\varphi = 0$ at $T = 0$, and $\sin\varphi = \dfrac{\pi T^{2}}{2\,qV_0\,mc^{2}}$. At the deflector $\sin\varphi = \dfrac{\pi\times(2.755)^{2}}{2\times0.0180\times938.27} = 0.706$, so $\varphi = 44.9^\circ$ and $\cos\varphi = 0.709$.

Step 5: The last turn. Its two crossings add $2qV_0\cos\varphi = 25.5\ \mathrm{keV}$, not $36\ \mathrm{keV}$. The radius is $r = p/qB$, and for slow protons $dr/r = dp/p = dT/2T$, so the distance between the last two turns is $R\,\dfrac{2qV_0\cos\varphi}{2T} = 0.240\ \mathrm{m}\times\dfrac{0.0255}{2\times2.755} = 1.11\ \mathrm{mm}$. With two digits kept the distance is $1.1\ \mathrm{mm}$. A count made crossing by crossing, with no integral, gives $1.11$ to $1.12\ \mathrm{mm}$. If every crossing is put at the peak of the voltage the distance comes out as $R\,qV_0/T = 1.6\ \mathrm{mm}$, which is too large by four parts in ten.

## Rubric

| # | Criterion | Points |
|---|---|---|
| c1 (final answer) | Gives the distance between the last two turns as 1.1 mm (two significant digits). | 5 |
| c2 | Finds, by any valid method, that the protons fall behind the voltage a little more at each half turn because their time of revolution grows with their energy, and that at the deflector the crossings lag the peak of the voltage by between 43 and 47 degrees. | 3 |
| c3 | Finds, by any valid method, that the last full turn adds between 24.5 and 26.5 keV to the energy of a proton. | 2 |

Common wrong answers: 1.6 mm, 0.78 mm, 0.56 mm, 1.5 mm, 1.2 mm, 1.0 mm

## Citations (task.json references)

Import .zip puts this text into the Citations box of the Sources section, on the Submit page and on the edit page of a
returned item. After an import, check that the box shows this text and not the citations of an earlier question.

No published source prints this value; the answer is derived in the solution from the motion of a charged particle in a uniform magnetic field, with the time of revolution growing with the energy of the particle, and from the energy added at the gap between the dees. The uploaded verification notes hold the closed form, an independent count made crossing by crossing, and the values that the cruder routes give.

## Verify box ("Please explain where to find or verify the answer" in the Sources section; paste by hand after Import .zip, the import leaves it empty)

The figure prints the field $1.00\ \mathrm{T}$, the amplitude $18.0\ \mathrm{kV}$ of the voltage between the dees and the radius $0.240\ \mathrm{m}$ of the path at the deflector. There $pc = qBRc = 71.95\ \mathrm{MeV}$ and the kinetic energy is $T = 2.755\ \mathrm{MeV}$, so a proton crosses the gap more than 150 times. The oscillator keeps the frequency $qB/2\pi m$, while a proton of energy $T$ needs $1 + T/mc^{2}$ times as long for a half turn, so each half turn puts the proton a phase $\pi T/mc^{2}$ further behind the voltage. With $d\varphi/dn = \pi T/mc^{2}$ and $dT/dn = qV_0\cos\varphi$ per crossing the lag follows $\sin\varphi = \pi T^{2}/(2qV_0mc^{2})$, which is $0.706$ at the deflector, so $\cos\varphi = 0.709$. The last turn adds $2qV_0\cos\varphi = 25.5\ \mathrm{keV}$ and the distance between the last two turns is $R\times25.5\ \mathrm{keV}/(2T) = 1.1\ \mathrm{mm}$, worked by hand. The most tempting wrong value puts every crossing at the peak of the voltage: $R\,qV_0/T = 1.6\ \mathrm{mm}$. The attached notes give the closed form and check it by a count made crossing by crossing, which gives $1.11$ to $1.12\ \mathrm{mm}$; the count is not needed to reach the answer.

## Upload

Import `ph2083-cyclotron-fixed-frequency-turn-spacing-at-deflector.zip` on the Submit page. It holds task.json, image.png, reference.txt (shown as verification_notes.txt).
A returned task goes back in through Import .zip on its edit page. Per-field copies are in fields/, for a returned
task whose question and sources stay the same and only single fields change.
