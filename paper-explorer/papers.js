const groups = [["Free fall and chaos","#91d4ff"],["Exterior gravity","#ffcb81"],["Clocks and collapse","#adbaff"],["Future boundaries","#e6b7e7"],["Synchronization and ML","#86dfc7"],["Literature","#aabedb"]];
const papers = [
  {
    "id": "1",
    "title": "Black Hole Interiors: From Exterior Simplicity to Chaotic Deformation",
    "label": "Falling clouds",
    "short": "Clouds",
    "group": 0,
    "pos": [
      0.17,
      0.3,
      0.12
    ],
    "file": "papers/black-hole-interiors/black-hole-interiors",
    "source": "papers/black-hole-interiors/black-hole-interiors.tex",
    "kind": "Geometry of free fall",
    "intro": "A freely falling cloud turns tidal forces into measurable changes in length. The paper follows three perpendicular diameters as the remaining time decreases.",
    "scope": "The sequence of shapes uses an illustrative clock and axis changes. It does not simulate a complete black hole interior.",
    "math": [
      [
        "Cloud volume",
        "V(t)=V_0\\frac{t}{t_0}",
        "Halving the remaining time halves the volume in one Kasner epoch."
      ],
      [
        "Kasner constraints",
        "\\sum_i p_i=\\sum_i p_i^2=1",
        "The directional powers add to one. A negative power stretches its axis as time runs down."
      ]
    ],
    "tags": [
      "Kasner",
      "Tides",
      "Free fall"
    ],
    "citations": [
      "uniqueness",
      "billiards"
    ],
    "findings": [
      [
        "Question",
        "What happens to a small cloud of particles falling toward a singularity?"
      ],
      [
        "Takeaway",
        "During a Kasner epoch the cloud loses volume at a steady rate while one axis can stretch. Predicting its shape through successive epochs requires a clock and a rule for tracking the axes."
      ]
    ],
    "code": "papers/black-hole-interiors/make_figures.py"
  },
  {
    "id": "2",
    "title": "Order and Chaos in Free Fall Inside a Black Hole",
    "label": "BKL statistics",
    "short": "BKL",
    "group": 0,
    "pos": [
      0.17,
      0.62,
      -0.08
    ],
    "file": "papers/bkl-collapse/bkl-collapse",
    "source": "papers/bkl-collapse/bkl-collapse.tex",
    "kind": "Ergodic theory",
    "intro": "A sequence of gravitational contractions alternates between long runs of weak stretching and short bursts of stronger stretching. How you count them matters.",
    "scope": "A time-weighted deformation also depends on epoch durations and the transport of the expanding axis.",
    "math": [
      [
        "Stretching exponent",
        "S(u)=\\frac{u}{1+u+u^2}",
        "The expanding direction has exponent −S. Large values of the Kasner parameter give weak stretching."
      ],
      [
        "Mean sum per era",
        "\\mathbb E[A]=\\frac{\\pi}{3\\sqrt{3}\\ln 2}",
        "The mean sum of the exponents is finite even though the mean number of epochs in an era is infinite."
      ]
    ],
    "tags": [
      "BKL",
      "Chaos",
      "Kasner"
    ],
    "citations": [
      "billiards",
      "uniqueness",
      "spikes"
    ],
    "findings": [
      [
        "Question",
        "Can stretching occur at every step while the average stretching exponent goes to zero?"
      ],
      [
        "Takeaway",
        "Yes, in the BKL map. Long eras contain many weak stretches. Counting each epoch equally drives the mean exponent to zero for almost every initial era parameter."
      ]
    ]
  },
  {
    "id": "3",
    "title": "Reconstructing a Black Hole Exterior from Interior Geometry",
    "label": "Reconstruction",
    "short": "Mass",
    "group": 1,
    "pos": [
      0.33,
      0.18,
      0.33
    ],
    "file": "papers/interior-exterior-reconstruction/interior-exterior-reconstruction",
    "source": "papers/interior-exterior-reconstruction/interior-exterior-reconstruction.tex",
    "kind": "Inverse problem",
    "intro": "The mass is a parameter shared by the interior and the exterior. The paper asks how much of that parameter survives a local measurement of a falling cloud.",
    "scope": "The calculation assumes a particular spacetime family and cloud motion. It gives no channel for a signal to cross the horizon outward.",
    "math": [
      [
        "Stretch per volume loss",
        "S=\\frac{M}{3M-2r}",
        "The same leading value, one third, is approached for every positive mass as the radius tends to zero."
      ],
      [
        "Inverse map",
        "M=\\frac{2rS}{3S-1}",
        "The small denominator explains the loss of precision near the singularity."
      ]
    ],
    "tags": [
      "Schwarzschild",
      "Inverse problem",
      "Tides"
    ],
    "citations": [
      "1",
      "lake",
      "uniqueness"
    ],
    "findings": [
      [
        "Question",
        "Could a falling observer infer the mass that determines the exterior field?"
      ],
      [
        "Takeaway",
        "In a specified Schwarzschild flow, stretching and areal radius determine the mass. Small errors in stretching matter increasingly near the singularity, where the leading behavior loses the mass dependence."
      ]
    ]
  },
  {
    "id": "4",
    "title": "A Lognormal Interior and Its Exterior Gravity",
    "label": "Lognormal dust",
    "short": "Dust",
    "group": 1,
    "pos": [
      0.8,
      0.17,
      -0.22
    ],
    "file": "papers/lognormal-interior-exterior/lognormal-interior-exterior",
    "source": "papers/lognormal-interior-exterior/lognormal-interior-exterior.tex",
    "kind": "Spherical dust",
    "intro": "Start with a family of clouds whose mass peaks at different radii. An exterior observer sees only the total mass in this spherical example.",
    "scope": "The calculation relies on spherical symmetry and a vacuum exterior. It leaves rotating, radiating configurations open.",
    "math": [
      [
        "Enclosed mass",
        "m(r)=\\frac{M}{Z}\\Phi\\left(\\frac{\\ln(r/r_0)}{\\sigma}\\right)",
        "The normal cumulative distribution Φ gives the fraction of mass inside the radius, with normalization Z at the edge."
      ],
      [
        "Outer mass",
        "m(b)=M",
        "Every profile in the comparison has the same mass at the matching radius b."
      ]
    ],
    "tags": [
      "Dust",
      "Schwarzschild",
      "Mass profile"
    ],
    "citations": [
      "1",
      "3",
      "birkhoff"
    ],
    "findings": [
      [
        "Question",
        "Can two different mass distributions produce the same exterior tides?"
      ],
      [
        "Takeaway",
        "Changing the width of a spherical dust profile changes the motion of its shells. At fixed total mass the surrounding vacuum has the same Schwarzschild geometry."
      ]
    ],
    "code": "papers/lognormal-interior-exterior/make_lognormal_figure.py"
  },
  {
    "id": "11",
    "title": "Three Different Interiors, One Kerr Exterior",
    "label": "Kerr interiors",
    "short": "Kerr interiors",
    "group": 1,
    "pos": [
      0.67,
      0.12,
      0.18
    ],
    "file": "worked-examples/kerr-interior",
    "source": "worked-examples/kerr-interior.tex",
    "kind": "Worked example",
    "intro": "How can three different interiors give the same exterior mass and spin?",
    "scope": "The construction permits unusual matter inside the hole. It fixes the exterior geometry by keeping all changes inside the horizons.",
    "math": [
      [
        "Key relation",
        "r_\\pm=M\\pm\\sqrt{M^2-a^2}",
        "The horizon radii bound the region in which this example changes the interior while preserving the Kerr exterior."
      ]
    ],
    "tags": [
      "Worked example"
    ],
    "citations": [],
    "findings": [
      [
        "Question",
        "How can three different interiors give the same exterior mass and spin?"
      ],
      [
        "Takeaway",
        "The horizon radii bound the region in which this example changes the interior while preserving the Kerr exterior."
      ]
    ],
    "code": "worked-examples/plot_kerr.py"
  },
  {
    "id": "13",
    "title": "Which black hole interiors remain possible?",
    "label": "Allowed interiors",
    "short": "Allowed interiors",
    "group": 1,
    "pos": [
      0.44,
      0.13,
      -0.15
    ],
    "file": "experiments/interior-admissibility/report",
    "source": "experiments/interior-admissibility/report.tex",
    "kind": "Research report",
    "intro": "Which interior changes survive horizon, exterior and matter constraints?",
    "scope": "The rotating and spherical models obey different matter assumptions. The separate calculations have no shared population likelihood.",
    "math": [
      [
        "Key relation",
        "m(s)=s^3[1+k(1-s^2)],\\quad m(1)=1",
        "A continuous family of spherical dust profiles has the same total mass and Schwarzschild exterior. Matter constraints restrict changes in the rotating model."
      ]
    ],
    "tags": [
      "Research report"
    ],
    "citations": [],
    "findings": [
      [
        "Question",
        "Which interior changes survive horizon, exterior and matter constraints?"
      ],
      [
        "Takeaway",
        "A continuous family of spherical dust profiles has the same total mass and Schwarzschild exterior. Matter constraints restrict changes in the rotating model."
      ]
    ],
    "code": "experiments/interior-admissibility/sweep.py"
  },
  {
    "id": "9",
    "title": "Global Boundary Constraints on Interior Deformation and Exterior Black Hole Multipoles",
    "label": "Exterior multipoles",
    "short": "Multipoles",
    "group": 1,
    "pos": [
      0.55,
      0.31,
      0.04
    ],
    "file": "papers/boundary-multipoles/boundary-multipoles",
    "source": "papers/boundary-multipoles/boundary-multipoles.tex",
    "kind": "Conditional prediction",
    "intro": "The paper links interior curvature, horizon shape and exterior gravity. It then asks which measurements of a binary could distinguish two candidate mass laws.",
    "scope": "The matching rule is an added assumption. GW241011 supplies a numerical scale example, with no new fit to detector strain.",
    "math": [
      [
        "Kerr quadrupole",
        "Q_{\\rm Kerr}=-ma^2",
        "The mass m and spin parameter a fix the quadrupole for an isolated Kerr black hole."
      ],
      [
        "Proposed matching law",
        "m_i^2(\\kappa_i-1)=b",
        "An assumed locally constant boundary scalar gives a shared area b. Connectedness on its own does not imply this law."
      ],
      [
        "Leading phase shift",
        "\\delta\\Psi=-\\frac{75 b(\\chi_1^2+\\chi_2^2)}{64m_1m_2 v}",
        "In a circular aligned-spin inspiral the component mass weights cancel inside the spin sum."
      ]
    ],
    "tags": [
      "Kerr",
      "Gravitational waves",
      "Quadrupole"
    ],
    "citations": [
      "3",
      "6",
      "lake",
      "uniqueness",
      "harris",
      "lvk"
    ],
    "findings": [
      [
        "Question",
        "Could gravitational waves distinguish a shared boundary from ordinary Kerr geometry?"
      ],
      [
        "Takeaway",
        "Kerr fixes the quadrupole once mass and spin are known. An extra matching rule predicts a correction that falls as inverse mass squared. The same signal could arise from a universal local coupling."
      ]
    ],
    "code": "papers/boundary-multipoles/checks.py"
  },
  {
    "id": "6",
    "title": "A Common Temporal Phase for Localized Gravitational Collapse",
    "label": "Collapse phase",
    "short": "Phase",
    "group": 2,
    "pos": [
      0.4,
      0.81,
      0.28
    ],
    "file": "papers/collapse-phase/collapse-phase",
    "source": "papers/collapse-phase/collapse-phase.tex",
    "kind": "Exact dust model",
    "intro": "Different regions can collapse at different proper times. The stricter test is whether the same phase still advances for an observer moving between them.",
    "scope": "The model assumes spherical dust patches in a closed universe. The funnel drawing illustrates a common label. The trapping calculation alone does not establish separate event horizons.",
    "math": [
      [
        "Shell lifetime",
        "T(\\chi)=2\\pi A(\\chi)",
        "A smaller value of A shortens a comoving shell’s lifetime."
      ],
      [
        "Exact clock test",
        "\\frac{A'(\\chi)}{A(\\chi)}H_*(\\chi)<1",
        "H* is the maximum in the slope test, taken over regular phases. The strict inequality keeps the phase gradient timelike."
      ]
    ],
    "tags": [
      "Collapse",
      "Dust",
      "Time"
    ],
    "citations": [
      "5",
      "ltb",
      "clock"
    ],
    "findings": [
      [
        "Question",
        "Can regions with different lifetimes share a clock that every observer sees advance?"
      ],
      [
        "Takeaway",
        "The dust development angle works when the lifetime profile passes a slope test. A steep but regular profile gives a counterexample even before neighboring shells cross."
      ]
    ],
    "code": "papers/collapse-phase/funnels.py"
  },
  {
    "id": "12",
    "title": "Two Collapses, One Future Boundary",
    "label": "Two collapses",
    "short": "Two collapses",
    "group": 2,
    "pos": [
      0.31,
      0.55,
      -0.08
    ],
    "file": "worked-examples/two-collapses",
    "source": "worked-examples/two-collapses.tex",
    "kind": "Worked example",
    "intro": "How can two dust cores end a billion years apart on one connected future boundary?",
    "scope": "The model uses two dust cores in a closed universe. Separate black hole event horizons remain unestablished. Connectedness uses the boundary framework of Paper 07.",
    "math": [
      [
        "Key relation",
        "T_i=2\\pi A_i",
        "Different local timescales give different lifetimes. Both cores approach the same terminal phase and retain distinct causal pasts."
      ]
    ],
    "tags": [
      "Worked example"
    ],
    "citations": [
      "6",
      "7"
    ],
    "findings": [
      [
        "Question",
        "How can two dust cores end a billion years apart on one connected future boundary?"
      ],
      [
        "Takeaway",
        "Different local timescales give different lifetimes. Both cores approach the same terminal phase and retain distinct causal pasts."
      ]
    ],
    "code": "worked-examples/plot_two_collapses.py"
  },
  {
    "id": "14",
    "title": "How early can a local collapse end?",
    "label": "Collapse timing",
    "short": "Collapse timing",
    "group": 2,
    "pos": [
      0.23,
      0.83,
      0.03
    ],
    "file": "experiments/boundary-observables/clock-note",
    "source": "experiments/boundary-observables/clock-note.tex",
    "kind": "Research note",
    "intro": "Does a connected future force local collapses to end nearly together?",
    "scope": "The small-ball lifetime bound requires simultaneous-bang dust and an everywhere increasing development angle. The boundary extension and packing results are proposed arguments for review.",
    "math": [
      [
        "Key relation",
        "0\\leq\\log\\frac{A_0}{A_c}<\\frac{9}{4\\pi}\\sin^3\\chi_b\\quad(\\tan\\chi_b\\leq1/5)",
        "For small patches the shared dust clock limits the lifetime gap. The note also argues that a connected future can survive failure of that clock condition."
      ]
    ],
    "tags": [
      "Research note"
    ],
    "citations": [
      "6",
      "7"
    ],
    "findings": [
      [
        "Question",
        "Does a connected future force local collapses to end nearly together?"
      ],
      [
        "Takeaway",
        "For small patches the shared dust clock limits the lifetime gap. The note also argues that a connected future can survive failure of that clock condition."
      ]
    ],
    "code": "experiments/boundary-observables/clock.py"
  },
  {
    "id": "5",
    "title": "A Common Temporal Boundary for Cosmological and Black Hole Singularities",
    "label": "Common time",
    "short": "Time",
    "group": 3,
    "pos": [
      0.69,
      0.84,
      -0.12
    ],
    "file": "papers/common-temporal-boundary/common-temporal-boundary",
    "source": "papers/common-temporal-boundary/common-temporal-boundary.tex",
    "kind": "Conjecture",
    "intro": "This note introduces the broader conjecture that motivates the collapse papers. It starts with a clock inside a Schwarzschild horizon and asks how to compare it with a second one.",
    "scope": "Identifying two labels is a convention. Additional physics would have to specify how boundary states relate.",
    "math": [
      [
        "Circular clock",
        "\\Theta(s)=e^{2\\pi i s/D}",
        "A history lasting D passes once around a circle. Its two limiting labels agree."
      ],
      [
        "Interior separation",
        "L=c\\sqrt{\\frac{r_s}{r}-1}\\,|\\Delta t|",
        "Inside Schwarzschild, the coordinate t is spatial. This separation can diverge as the radius tends to zero."
      ]
    ],
    "tags": [
      "Singularities",
      "Time",
      "Cosmology"
    ],
    "citations": [
      "arrow"
    ],
    "findings": [
      [
        "Question",
        "Could the Big Bang, a final crunch and local collapses share a time label?"
      ],
      [
        "Takeaway",
        "A circular clock can assign the same label to both ends of a history. Distinct tidal fields and causal pasts can still distinguish those limits."
      ]
    ]
  },
  {
    "id": "7",
    "title": "One Connected Future Boundary for Localized Dust Collapse",
    "label": "Connected boundary",
    "short": "Boundary",
    "group": 3,
    "pos": [
      0.46,
      0.56,
      0.38
    ],
    "file": "papers/collapse-phase/future-boundary",
    "source": "papers/collapse-phase/future-boundary.tex",
    "kind": "Proposed proof",
    "intro": "Each endpoint is described by the events that could have sent it a signal. The argument follows the light cones through the transition between an early collapse and its surroundings.",
    "scope": "The proof is a draft for this model. The distance comparison uses homogeneous lines of sight and cannot measure future topology.",
    "math": [
      [
        "Endpoint map",
        "S^3\\longrightarrow\\widehat{\\partial}M,\\quad x\\mapsto P_x",
        "The proposed homeomorphism assigns each spatial label the chronological past of its comoving history."
      ],
      [
        "Remaining reach",
        "d_{S^3}(x(\\eta),x_*)\\leq 2(2\\pi-\\eta)",
        "Late in collapse the remaining angular distance that light can travel shrinks to zero."
      ]
    ],
    "tags": [
      "Causal boundary",
      "Pantheon+",
      "Dust"
    ],
    "citations": [
      "6",
      "harris",
      "pantheon"
    ],
    "findings": [
      [
        "Question",
        "Can distinct endings belong to one connected boundary?"
      ],
      [
        "Takeaway",
        "The draft argues that the terminal causal pasts in the closed dust model form a three-sphere. A supernova fit disfavors the homogeneous dust background, while two modified futures give identical distances."
      ]
    ],
    "code": "experiments/boundary-distances/fit.py"
  },
  {
    "id": "15",
    "title": "When is a connected future automatic?",
    "label": "Connected futures",
    "short": "Connected futures",
    "group": 3,
    "pos": [
      0.64,
      0.64,
      -0.2
    ],
    "file": "experiments/boundary-observables/connected",
    "source": "experiments/boundary-observables/connected.tex",
    "kind": "Research note",
    "intro": "Which global assumptions force the future boundary to be connected?",
    "scope": "The proposed result assumes a connected globally hyperbolic spacetime with compact Cauchy surfaces and a Hausdorff entire future chronological completion. These assumptions require checking in each model.",
    "math": [
      [
        "Key relation",
        "\\mathcal B=\\widehat{\\mathcal M}\\setminus\\mathcal M",
        "Under the stated assumptions, the note argues that the future boundary is nonempty, compact and connected. It leaves the number of endpoints open."
      ]
    ],
    "tags": [
      "Research note"
    ],
    "citations": [
      "7"
    ],
    "findings": [
      [
        "Question",
        "Which global assumptions force the future boundary to be connected?"
      ],
      [
        "Takeaway",
        "Under the stated assumptions, the note argues that the future boundary is nonempty, compact and connected. It leaves the number of endpoints open."
      ]
    ]
  },
  {
    "id": "8",
    "title": "Does One Future Boundary Survive Rotation and Accelerated Expansion?",
    "label": "Rotating boundary",
    "short": "Rotation",
    "group": 3,
    "pos": [
      0.84,
      0.53,
      -0.14
    ],
    "file": "papers/collapse-phase/rotating-boundary",
    "source": "papers/collapse-phase/rotating-boundary.tex",
    "kind": "Research draft",
    "intro": "A rotating hole and an expanding universe put two different futures in the same solution. The argument tracks infalling paths, escaping paths and observers who remain between the horizons.",
    "scope": "The calculation covers one stationary exterior with a pre-existing hole. It does not settle the case of several holes formed by collapse.",
    "math": [
      [
        "Proposed topology",
        "\\widehat{\\partial} M\\cong\\mathbb R^3\\vee\\mathbb R^3",
        "Two copies of three-dimensional space meet at their origins. Removing the joining point disconnects them."
      ],
      [
        "Horizon equation",
        "(r^2+a^2)(1-\\lambda r^2)-2r=0",
        "In units of mass one, the three positive simple roots locate the horizons in the parameter range studied."
      ]
    ],
    "tags": [
      "Kerr",
      "Causal boundary",
      "Cosmology"
    ],
    "citations": [
      "7",
      "harris",
      "klein",
      "stability"
    ],
    "findings": [
      [
        "Question",
        "Does a connected future require every observer to reach a singularity?"
      ],
      [
        "Takeaway",
        "For a specified Kerr–de Sitter domain, the draft proposes that two families of endpoints join at one exterior past. The expanding side reaches a regular infinity. The zero-spin comparison has the same proposed topology."
      ]
    ]
  },
  {
    "id": "10",
    "title": "White Holes and the Big Bang: From Time-Reversed Collapse to a Daughter-Universe Conjecture",
    "label": "White holes",
    "short": "Bounce",
    "group": 3,
    "pos": [
      0.95,
      0.87,
      0.06
    ],
    "file": "papers/white-holes-and-the-big-bang/white-holes-and-the-big-bang",
    "source": "papers/white-holes-and-the-big-bang/white-holes-and-the-big-bang.tex",
    "kind": "Conjectural note",
    "intro": "The note compares a white hole with the early universe and examines what it would take to join collapse to an expanding daughter universe.",
    "scope": "The obstruction is restricted to a smooth, nondegenerate bounce in spatially flat classical cosmology. It leaves other transition models open.",
    "math": [
      [
        "Bounce condition",
        "H_b=0,\\quad\\dot H_b>0",
        "At a smooth nondegenerate minimum of the scale factor the expansion rate passes through zero."
      ],
      [
        "Flat case",
        "\\dot H=-4\\pi G(\\rho+p)",
        "At the bounce a positive derivative requires the density plus pressure to be negative."
      ]
    ],
    "tags": [
      "White holes",
      "Cosmology",
      "Big Bang"
    ],
    "citations": [
      "bounce"
    ],
    "findings": [
      [
        "Question",
        "Could a black hole give rise to an expanding universe?"
      ],
      [
        "Takeaway",
        "Reversing collapse gives an expanding geometry. Connecting the two across a singularity requires an extra rule. A smooth, flat cosmological bounce would violate the null energy condition under the stated assumptions."
      ]
    ]
  },
  {
    "id": "16",
    "title": "The 100 Meter Dash Problem",
    "label": "100 meter dash",
    "short": "Race analogy",
    "group": 4,
    "pos": [
      0.86,
      0.72,
      0.2
    ],
    "file": "worked-examples/100-meter-dash-problem",
    "source": "worked-examples/100-meter-dash-problem.tex",
    "kind": "Worked example",
    "intro": "What does a shared finish surface establish, and can lane geometry make different runners finish together?",
    "scope": "The race is an analogy with prescribed constant physical speeds. Its finishes are regular events. The synchronization extension tunes physical lane lengths to the chosen speeds; it does not establish a synchronization mechanism for black hole collapse.",
    "math": [
      [
        "Independent motion",
        "\\frac{dx_i}{dt}=\\frac{L}{T_i},\\qquad x_i(0)=0",
        "Independent runners can reach the same finish surface at different times. A shared final progress label does not change their elapsed times."
      ],
      [
        "Choose lane geometry",
        "d\\ell^2=a(u)^2dx^2+b^2du^2,\\qquad a(u)=\\frac{v(u)T_*}{L}",
        "The scale factor changes the physical lane length while keeping the finish coordinate fixed."
      ],
      [
        "Common physical finish time",
        "\\frac{dx}{dt}=\\frac{v(u)}{a(u)}=\\frac{L}{T_*},\\qquad t_{\\mathrm{finish}}=T_*",
        "With the lane lengths chosen to compensate for the prescribed speeds, every runner finishes at the same original clock time."
      ]
    ],
    "tags": [
      "Race analogy",
      "Connected boundary",
      "Synchronization",
      "Spatial geometry"
    ],
    "citations": [
      "6",
      "7",
      "12"
    ],
    "findings": [
      [
        "Question",
        "Can a connected finish surface or common phase imply more than membership in a geometric structure?"
      ],
      [
        "Takeaway",
        "A shared surface alone gives no additional coupling. Changing physical lane lengths can synchronize fixed-speed runners. A comparable claim for collapse needs physical equations that determine geometry and motion together."
      ]
    ],
    "code": "worked-examples/plot_synchronized_dash.py"
  },
  {
    "id": "17",
    "title": "Different Distances, One Finish Time",
    "label": "Matched motion",
    "short": "Motion",
    "pos": [
      0.68,
      0.46,
      0.17
    ],
    "file": "worked-examples/synchronized-motion",
    "kind": "Conservation and kinematics",
    "intro": "One runner covers 110 meters while another covers 100. What would make them stay level at every fraction of the race?",
    "scope": "The lanes share a normalized force law. Equal initial progress and forward normalized energies are imposed. A fixed total energy alone leaves the split between runners undetermined.",
    "math": [
      [
        "Energy difference",
        "D=\\varepsilon_A-\\varepsilon_B=0",
        "Each normalized energy is conserved. Equal values select the synchronized solution."
      ],
      [
        "Progress rate",
        "\\dot s=\\sqrt{\\frac{2(\\varepsilon-W(s))}{\\gamma(s)}}",
        "On the forward branch, equal energies above the potential barrier give the same progress law."
      ]
    ],
    "tags": [
      "Synchronization",
      "Conservation",
      "Geometry"
    ],
    "citations": [
      "16"
    ],
    "findings": [
      [
        "Geometry",
        "The two runners move at different physical speeds because the lanes have different lengths."
      ],
      [
        "Dynamics",
        "A conserved difference preserves an initial match. It does not correct an arbitrary mismatch."
      ]
    ],
    "group": 4,
    "source": "worked-examples/synchronized-motion.tex"
  },
  {
    "id": "18",
    "title": "Learning a Common Clock",
    "label": "Learning a clock",
    "short": "ML clock",
    "pos": [
      0.86,
      0.34,
      -0.05
    ],
    "file": "worked-examples/learning-a-common-clock",
    "kind": "Machine learning on simulated routes",
    "intro": "Can we predict who will finish together without knowing route lengths or controlling speeds? The study moves from two runners to twelve simulated road networks.",
    "scope": "The model learns from edge crossings on familiar roads. A shared reservoir couples the travelers. Matching arrival times leaves room for different progress along the way.",
    "math": [
      [
        "Common clock",
        "A(t)=\\int_0^t a(u)\\,du",
        "The shared rate factor determines how quickly exposure accumulates."
      ],
      [
        "Route requirement",
        "D_i=\\int_0^{L_i}\\frac{dx}{f_i(x)}",
        "With a positive common rate factor and sufficient resource, equal exposure requirements give equal finish times."
      ]
    ],
    "tags": [
      "Synchronization",
      "Machine learning",
      "Graphs",
      "Conservation"
    ],
    "citations": [
      "16",
      "17"
    ],
    "code": "experiments/hidden-road-synchronization/bridge.py",
    "findings": [
      [
        "Learning the motion",
        "Sparse regression recovers a progress law from 40 simulated pairs. Mean relative finish-time error is 0.096% on 80 new configurations."
      ],
      [
        "Choosing a partner",
        "Matching estimated exposure gives 445 close finishes in 1,152 queries. Matching fuel demand gives 32, and random pairing gives 10."
      ]
    ],
    "group": 4,
    "source": "worked-examples/learning-a-common-clock.tex"
  },
  {
    "id": "19",
    "title": "Two Straight Paths, One Finish Plane",
    "label": "Finish plane",
    "short": "Plane",
    "group": 4,
    "pos": [
      0.55,
      0.43,
      -0.18
    ],
    "file": "worked-examples/finish-plane",
    "source": "worked-examples/finish-plane.tex",
    "code": "worked-examples/finish_plane.py",
    "kind": "Geometry and kinematics",
    "intro": "Can two runners keep their original speeds and still reach a plane 100 meters ahead together? One runs straight ahead and the faster runner takes a straight diagonal.",
    "scope": "Free motion conserves Q for any launch direction. Choosing zero selects equal forward speeds. The model leaves the launch direction as an initial condition.",
    "math": [
      [
        "Common arrival",
        "\\mathbf n\\cdot(\\mathbf v_A-\\mathbf v_B)=0",
        "The relative velocity lies parallel to the plane. Both runners must move toward it from the same starting point."
      ],
      [
        "Conserved aggregate",
        "Q=\\dot x_A^2-\\dot x_B^2",
        "Half of Q is the difference in forward kinetic energy per unit mass. Zero Q means equal forward speeds when both runners move toward the plane."
      ],
      [
        "Spatial line element",
        "d\\ell^2=dx^2+h_{ab}(x,y)\\,dy^a dy^b",
        "The coordinate x measures forward distance along normals to the finish surfaces. The transverse metric h measures distances along each surface."
      ],
      [
        "Forward acceleration",
        "\\ddot x=\\frac12\\partial_x h_{ab}\\dot y^a\\dot y^b",
        "In this metric class, free motion conserves Q for all pairs exactly when the transverse metric is independent of x."
      ],
      [
        "Launch angle",
        "\\cos\\theta=\\frac{v_B}{v_A}=\\frac{10}{11}",
        "A runs at about 24.62 degrees to the forward direction."
      ]
    ],
    "tags": [
      "Synchronization",
      "Kinematics",
      "Velocity",
      "Geometry"
    ],
    "citations": [
      "16",
      "17",
      "18"
    ],
    "findings": [
      [
        "Shared splits",
        "Both runners reach 50 meters of forward progress at 5.5 seconds and 100 meters at 11 seconds."
      ],
      [
        "Distinct endpoints",
        "A travels 110 meters and B travels 100. The two finish points are 45.83 meters apart."
      ]
    ]
  }
];
