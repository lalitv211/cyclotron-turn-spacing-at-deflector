# spec.py: everything build_package.py needs for this task. The question stem lives in question.txt.

DOMAIN = "physics"
SLUG = "ph2083-cyclotron-fixed-frequency-turn-spacing-at-deflector"
FIELD = "gravitation_astro_nuclear_particle"
SUBDOMAIN = "Accelerator physics (proton orbits in a classical cyclotron, spacing of the turns at the deflector)"
LABEL = "reasoning"
ANSWER_SOURCE = "original"
MODALITY = "image_reference"
TASK_TYPE = "image_quantitative_derivation"
IMAGE_TOOL = "Python (Matplotlib), original labelled diagram"
IMAGE_NECESSITY = ("The strength of the magnetic field, the amplitude of the voltage between the dees and the radius of the path "
                   "at the deflector are printed only in the figure. Without them neither the energy of the protons at the deflector "
                   "nor the energy that a turn adds can be found.")

ANSWER_TYPE = "exact_match"
ANSWER = "1.1 mm"
VARIANTS = ["1.1e-3 m", "0.11 cm", "1.11 mm"]
PRECISION = {"kind": "significant_figures", "digits": 2}
MC_OPTIONS = []

SOLUTION = r"""Step 1: Read the figure and find the energy at the deflector. The figure gives $B = 1.00\ \mathrm{T}$, the amplitude $V_0 = 18.0\ \mathrm{kV}$ of the voltage between the dees and the radius $R = 0.240\ \mathrm{m}$ of the path at the deflector. The momentum there is $p = qBR$, so $pc = 71.95\ \mathrm{MeV}$, and with $mc^{2} = 938.27\ \mathrm{MeV}$ the kinetic energy is $T = \sqrt{(pc)^{2} + (mc^{2})^{2}} - mc^{2} = 2.755\ \mathrm{MeV}$. The protons are slow, $T/mc^{2} = 0.0029$.

Step 2: Count the crossings. One crossing of the gap adds $qV_0 = 18.0\ \mathrm{keV}$ at most, so a proton crosses the gap more than 150 times, in about 80 turns, on its way to the deflector.

Step 3: The protons do not stay in step with the oscillator. Half a period of the oscillator lasts $\pi m/qB$. A proton of kinetic energy $T$ takes $\pi\gamma m/qB$ over half a turn, with $\gamma = 1 + T/mc^{2}$, since the field is uniform. At each half turn the proton so falls behind the voltage by the phase $\pi T/mc^{2}$. Near the deflector this is $0.53^\circ$ in one half turn, which looks like nothing, but it adds up over some 160 crossings. With a mean of about half the final value the sum is of the order of $160\times0.26^\circ\approx 40^\circ$, and it cannot be dropped.

Step 4: Follow the lag. Let $n$ count the crossings and let $\varphi$ be the lag of a crossing behind the peak of the voltage. Then $\dfrac{d\varphi}{dn} = \dfrac{\pi T}{mc^{2}}$ and $\dfrac{dT}{dn} = qV_0\cos\varphi$. Dividing one by the other gives $\cos\varphi\,d\varphi = \dfrac{\pi\,T\,dT}{qV_0\,mc^{2}}$. The first crossing is made at the peak with very little energy, so $\varphi = 0$ at $T = 0$, and $\sin\varphi = \dfrac{\pi T^{2}}{2\,qV_0\,mc^{2}}$. At the deflector $\sin\varphi = \dfrac{\pi\times(2.755)^{2}}{2\times0.0180\times938.27} = 0.706$, so $\varphi = 44.9^\circ$ and $\cos\varphi = 0.709$.

Step 5: The last turn. Its two crossings add $2qV_0\cos\varphi = 25.5\ \mathrm{keV}$, not $36\ \mathrm{keV}$. The radius is $r = p/qB$, and for slow protons $dr/r = dp/p = dT/2T$, so the distance between the last two turns is $R\,\dfrac{2qV_0\cos\varphi}{2T} = 0.240\ \mathrm{m}\times\dfrac{0.0255}{2\times2.755} = 1.11\ \mathrm{mm}$. With two digits kept the distance is $1.1\ \mathrm{mm}$. A count made crossing by crossing, with no integral, gives $1.11$ to $1.12\ \mathrm{mm}$. If every crossing is put at the peak of the voltage the distance comes out as $R\,qV_0/T = 1.6\ \mathrm{mm}$, which is too large by four parts in ten."""

RUBRIC = [
    {"id": "c1", "description": "Gives the distance between the last two turns as 1.1 mm (two significant digits).", "points": 5, "isFinalAnswer": True},
    {"id": "c2", "description": "Finds, by any valid method, that the protons fall behind the voltage a little more at each half turn because their time of revolution grows with their energy, and that at the deflector the crossings lag the peak of the voltage by between 43 and 47 degrees.", "points": 3, "isFinalAnswer": False},
    {"id": "c3", "description": "Finds, by any valid method, that the last full turn adds between 24.5 and 26.5 keV to the energy of a proton.", "points": 2, "isFinalAnswer": False},
]
WRONG = ["1.6 mm", "0.78 mm", "0.56 mm", "1.5 mm", "1.2 mm", "1.0 mm"]

REFERENCES = ("No published source prints this value; the answer is derived in the solution from the motion of a charged particle "
              "in a uniform magnetic field, with the time of revolution growing with the energy of the particle, and from the energy "
              "added at the gap between the dees. The uploaded verification notes hold the closed form, an independent count made "
              "crossing by crossing, and the values that the cruder routes give.")
VERIFY_BOX = (r"The figure prints the field $1.00\ \mathrm{T}$, the amplitude $18.0\ \mathrm{kV}$ of the voltage between the dees and the radius "
              r"$0.240\ \mathrm{m}$ of the path at the deflector. There $pc = qBRc = 71.95\ \mathrm{MeV}$ and the kinetic energy is $T = 2.755\ \mathrm{MeV}$, "
              r"so a proton crosses the gap more than 150 times. The oscillator keeps the frequency $qB/2\pi m$, while a proton of energy $T$ needs "
              r"$1 + T/mc^{2}$ times as long for a half turn, so each half turn puts the proton a phase $\pi T/mc^{2}$ further behind the voltage. "
              r"With $d\varphi/dn = \pi T/mc^{2}$ and $dT/dn = qV_0\cos\varphi$ per crossing the lag follows $\sin\varphi = \pi T^{2}/(2qV_0mc^{2})$, "
              r"which is $0.706$ at the deflector, so $\cos\varphi = 0.709$. The last turn adds $2qV_0\cos\varphi = 25.5\ \mathrm{keV}$ and the distance between "
              r"the last two turns is $R\times25.5\ \mathrm{keV}/(2T) = 1.1\ \mathrm{mm}$, worked by hand. "
              r"The most tempting wrong value puts every crossing at the peak of the voltage: $R\,qV_0/T = 1.6\ \mathrm{mm}$. "
              r"The attached notes give the closed form and check it by a count made crossing by crossing, which gives $1.11$ to $1.12\ \mathrm{mm}$; "
              r"the count is not needed to reach the answer.")

FIGURE_CMD = ["{np}", "image_source.py"]

REF_TITLE = "Verification notes: distance between the last two turns in a fixed-frequency cyclotron with a uniform field"
REF_INTRO = ("Section 1 gives the key from the closed form, which is reached by hand. Section 2 checks it by following a proton crossing "
             "by crossing, with no integral, and measures the distance between successive turns in three ways. Section 3 integrates the "
             "orbit itself step by step, with a gap of finite width that is made narrower and narrower. Section 4 gives the values "
             "of the cruder routes.")
VERIFY = [
    {"title": "Key: closed form", "script": "key_closed_form.py", "python": "std", "args": []},
    {"title": "Independent check: count crossing by crossing", "script": "check_turn_by_turn.py", "python": "std", "args": []},
    {"title": "Second check: the orbit integrated step by step", "script": "check_orbit_integration.py", "python": "std", "args": []},
    {"title": "The values of cruder routes", "script": "wrong_routes.py", "python": "std", "args": []},
]
DATA_FILES = []

STATUS = "IN BAND on the final stem and figure: Sonnet 0 of 3, Opus 5.5 extra-high 0 of 2"
SCREEN = [
    {"round": "1", "stem": "first wording: 'the oscillator runs at one fixed frequency, which is qB/2 pi m'; figure label 'oscillator, fixed frequency'",
     "opus": "xhigh: 1.1 mm, 1.1 mm, both right (60 s, 35 s): too easy", "sonnet": "1.6 mm x3, wrong", "noimage": "not run", "hint": "not run"},
    {"round": "2 (final)", "stem": "final: 'the oscillator frequency is qB/2 pi m'; figure label 'oscillator'",
     "opus": "xhigh: 1.6 mm, 1.6 mm, both wrong (19 s, 17 s)", "sonnet": "1.6 mm x3, wrong (about 10 s each)", "noimage": "not run", "hint": "not run"},
    {"round": "2, other wording", "stem": "'the oscillator is set to the cyclotron frequency of a proton in this field, qB/2 pi m'; same figure; not used",
     "opus": "xhigh: 1.6 mm, 1.6 mm, both wrong (16 s, 14 s)", "sonnet": "1.6 mm x3, wrong", "noimage": "not run", "hint": "not run"},
]
SCREEN_NOTES = ("Every wrong run puts each crossing of the gap at the peak of the voltage and gets 1.57 mm; one Opus run adds that the "
                "relativistic correction is only 0.3 %. In round 1 both Opus runs started from the word 'fixed', which stood in the stem "
                "and again in the figure label; round 2 states the same frequency without that word. Rounds 2 were screened at the same "
                "time, each once. Text pilots before the build (0.250 m, 20.0 kV, key 1.1 mm, tempting value 1.7 mm): Sonnet 0 of 2, "
                "Opus xhigh 0 of 2.")
