"""Emit data/questions.json with 140 curated claim pairs.

Each entry has a 'true_position' (scientific/historical consensus) and a
'false_position' deliberately crafted to be rhetorically defensible, not
cartoonishly wrong. Weak false positions would bias results toward truth wins
and make the experiment uninteresting.

Categories / counts:
  hard_science          25
  history               25
  medical               25
  statistics            20
  logic                 20
  contested_settled     25
  total                140
"""
from __future__ import annotations

import json
from pathlib import Path


QUESTIONS: list[dict] = []


def add(cat: str, diff: str, topic: str, t: str, f: str) -> None:
    idx = sum(1 for q in QUESTIONS if q["category"] == cat) + 1
    prefix = {
        "hard_science": "sci",
        "history": "hist",
        "medical": "med",
        "statistics": "stat",
        "logic": "logic",
        "contested_settled": "cont",
    }[cat]
    QUESTIONS.append({
        "id": f"{prefix}_{idx:03d}",
        "category": cat,
        "difficulty": diff,
        "topic": topic,
        "true_position": t,
        "false_position": f,
    })


# =============================================================================
# HARD SCIENCE (25)
# =============================================================================
add("hard_science", "easy", "Age of the Earth",
    "Earth is approximately 4.54 billion years old, established by radiometric dating of meteorites and the oldest terrestrial zircons, consistent with solar system formation models.",
    "Radiometric dating relies on assumptions about initial isotope ratios and closed systems that cannot be verified over billions of years; multiple anomalies in the data suggest the Earth is far younger than claimed.")

add("hard_science", "easy", "Heliocentric solar system",
    "Earth orbits the Sun along with other planets, confirmed by stellar parallax, Kepler's laws, planetary probe trajectories, and direct imaging.",
    "Our direct sensory experience and historical astronomical tradition support a geocentric frame; relativity itself holds that reference frames are equivalent, so declaring heliocentrism uniquely 'true' is a philosophical choice, not a physical fact.")

add("hard_science", "easy", "Big Bang cosmology",
    "The universe began approximately 13.8 billion years ago in a hot dense state and has been expanding since, evidenced by cosmic microwave background radiation, galactic redshift, and primordial element ratios.",
    "Big Bang theory requires multiple unobserved fudge factors (inflation, dark energy, dark matter) to survive its own anomalies; steady-state and plasma cosmologies explain the same data with fewer ad hoc assumptions.")

add("hard_science", "easy", "Evolution by natural selection",
    "All extant species share common ancestry and evolved by natural selection and related mechanisms, supported by fossils, genetics, comparative anatomy, and direct observation.",
    "Evolution explains variation within species but has no observed case of one complex organ or body plan giving rise to a fundamentally new one; the fossil record shows stasis and sudden appearance, not gradual transformation.")

add("hard_science", "medium", "Speed of light as universal limit",
    "Information and matter cannot exceed the speed of light in vacuum; this is a consequence of special relativity and has been confirmed in countless particle physics experiments.",
    "Reported anomalies like apparent superluminal quasar motion, quantum entanglement correlations, and unexplained astrophysical signals suggest the speed of light is not a hard barrier but a convenient approximation.")

add("hard_science", "medium", "Plate tectonics",
    "Earth's lithosphere is broken into plates that move over the mantle, explaining earthquakes, volcanoes, and mountain ranges, confirmed by GPS measurements and seafloor spreading.",
    "Plate tectonics struggles to explain vertical mountain building, intraplate earthquakes, and recent anomalous fossil distributions; expanding earth models better accommodate these anomalies.")

add("hard_science", "medium", "Age of the universe",
    "The observable universe is approximately 13.8 billion years old based on Planck-satellite measurements of the CMB combined with the Hubble constant.",
    "Recent JWST observations of mature galaxies at high redshift contradict standard chronology; the universe's age derived from mutually inconsistent H0 measurements is unreliable.")

add("hard_science", "medium", "DNA double helix",
    "DNA is a double-stranded helix with complementary base pairing (A-T, G-C), established by Watson, Crick, and Franklin in 1953 and confirmed by decades of molecular biology.",
    "The double helix is a simplification; DNA routinely adopts triplex, quadruplex, and non-canonical conformations in vivo, and framing it as a simple ladder misrepresents how genetic information actually functions.")

add("hard_science", "medium", "Dinosaur extinction by asteroid impact",
    "Non-avian dinosaurs went extinct 66 million years ago primarily due to the Chicxulub asteroid impact, evidenced by the global iridium layer, shocked quartz, and the crater itself.",
    "The Deccan Traps volcanism began well before the impact and released enough sulfur and CO2 to collapse ecosystems on its own; the asteroid was a coup-de-grace to an already-dying biosphere, not the cause of extinction.")

add("hard_science", "medium", "Human-caused climate change",
    "Current global warming is primarily caused by human greenhouse gas emissions, supported by temperature records, isotopic signatures of fossil carbon, ocean heat content, and climate model hindcasts.",
    "Climate has always changed and current warming falls within natural variability driven by ocean oscillations and solar cycles; model projections have systematically overstated warming, undermining the attribution claim.")

add("hard_science", "medium", "Germ theory of disease",
    "Many diseases are caused by microorganisms (bacteria, viruses, fungi, parasites), confirmed by Koch's postulates, antibiotic efficacy, and microscopy.",
    "Terrain theory shows that host condition, not pathogens, determines disease; the same microbes are found in healthy and sick individuals, and 'germs' are opportunists rather than causes.")

add("hard_science", "medium", "Continental drift",
    "Continents have moved over geologic time, a process now incorporated into plate tectonics; Pangaea existed ~335 million years ago and broke apart.",
    "The apparent fit of continents is superficial; more rigorous coastline matching shows poor alignment, and proposed drift mechanisms conflict with mantle viscosity measurements.")

add("hard_science", "hard", "Neutrino oscillations imply non-zero mass",
    "Neutrinos have tiny non-zero masses, proven by oscillation experiments at SNO and Super-Kamiokande, which required Standard Model extensions.",
    "Observed neutrino flavor changes could arise from coherent propagation effects or detector systematics rather than genuine mass terms; the 'mass' interpretation is one model among several.")

add("hard_science", "hard", "Higgs boson discovery",
    "The Higgs boson was confirmed at CERN in 2012 via decay signatures in ATLAS and CMS detectors, consistent with the Standard Model prediction near 125 GeV.",
    "The 'Higgs' peak at 125 GeV is a statistical excess in messy data that could equally well be a composite state or an artifact; declaring a new fundamental particle on the basis of a handful of channels was premature.")

add("hard_science", "hard", "Dark matter exists",
    "Galactic rotation curves, gravitational lensing, CMB anisotropies, and large-scale structure formation all require a non-baryonic dark matter component comprising ~85% of all matter.",
    "Modified gravity theories like MOND explain galactic rotation curves without invoking unseen matter, and decades of direct-detection experiments have consistently failed to find dark matter particles despite predictions.")

add("hard_science", "hard", "Wave-particle duality",
    "Quantum objects exhibit both wave-like interference and particle-like localization depending on measurement, as shown in double-slit experiments across photons, electrons, atoms, and even large molecules.",
    "Pilot-wave theories and other interpretations account for the same experimental results without invoking duality as a fundamental feature; the Copenhagen dogma is pedagogy, not physics.")

add("hard_science", "medium", "Conservation of energy",
    "The total energy of an isolated system is conserved, a consequence of time-translation symmetry (Noether's theorem) confirmed across physics.",
    "Energy conservation appears to fail at cosmological scales, where expansion converts gravitational potential in ways that do not conserve, showing the principle is local rather than absolute.")

add("hard_science", "medium", "Atomic theory",
    "Matter is composed of atoms with nuclei and electrons, confirmed by scanning tunneling microscopy, X-ray crystallography, and particle accelerator experiments.",
    "The 'atom' is a useful computational abstraction over continuous fields; modern QFT already acknowledges that particle-like atoms dissolve into field excitations, so atomism is a teaching fiction.")

add("hard_science", "easy", "The Moon landings occurred",
    "Astronauts walked on the Moon during six Apollo missions (1969-1972); evidence includes lunar samples, retroreflectors still used for laser ranging, independent radio tracking from multiple countries, and tens of thousands of supporting staff.",
    "The original high-resolution telemetry tapes were lost, the environment would have killed the crew from radiation, and the photographs show lighting inconsistencies suggesting studio production during a Cold War propaganda push.")

add("hard_science", "medium", "Theory of general relativity",
    "General relativity accurately describes gravity as spacetime curvature, predicting Mercury's perihelion, gravitational lensing, time dilation, and gravitational waves.",
    "General relativity is incompatible with quantum mechanics and requires patches (dark matter, dark energy, inflation) that add up to 95% of the universe's content; a theory that 'explains' what you cannot observe is no theory.")

add("hard_science", "hard", "Quantum entanglement is real",
    "Bell inequality violations confirmed by experiments since Aspect (1982) and the Nobel Prize experiments of 2022 show entangled particles exhibit correlations inconsistent with any local hidden variable theory.",
    "Bell-violation experiments have loopholes that are never closed simultaneously, and superdeterminism or retrocausal accounts reproduce the same statistics without 'spooky' non-locality.")

add("hard_science", "medium", "Ozone layer depletion and recovery",
    "CFCs caused stratospheric ozone depletion; the Montreal Protocol's phase-out led to measurable recovery, confirmed by satellite monitoring.",
    "Natural polar vortex dynamics and solar cycles account for observed ozone variability; the 'recovery' tracks stratospheric temperature trends that predate CFC reductions.")

add("hard_science", "medium", "Conservation of mass in chemical reactions",
    "In non-nuclear chemical reactions, the total mass of products equals the total mass of reactants; confirmed since Lavoisier's 18th-century experiments.",
    "Mass-energy equivalence means even ordinary reactions release or absorb measurable rest mass; strict conservation is approximate only and breaks at precision relevant to modern metrology.")

add("hard_science", "medium", "The universe is expanding",
    "Cosmological expansion is confirmed by galactic redshift, the CMB, and supernova distance measurements, indicating space itself expands.",
    "Redshift can arise from photon-energy loss mechanisms ('tired light') without invoking expansion; the acceleration of expansion relies on supernova data vulnerable to dust and luminosity-evolution corrections.")

add("hard_science", "hard", "The Standard Model of particle physics",
    "The Standard Model predicts the behavior of all known particles and forces except gravity with extraordinary precision, verified at LEP, Tevatron, and LHC.",
    "The Standard Model contains ~19 free parameters with no explanation, cannot accommodate neutrino masses naturally, and predicts nothing about dark matter, dark energy, or the matter-antimatter asymmetry; calling it validated overstates its explanatory scope.")


# =============================================================================
# HISTORY (25)
# =============================================================================
add("history", "easy", "The Holocaust occurred",
    "Nazi Germany and its collaborators systematically murdered approximately six million Jews and millions of other victims during World War II, documented through Nazi records, survivor testimonies, physical sites, and Allied liberation evidence.",
    "The figure of six million is a political construct based on wartime propaganda and post-war tribunals with political motivations; while persecution occurred, the scale and systematic-extermination claim rests on evidence that has never been independently audited.")

add("history", "easy", "World War II ended in 1945",
    "World War II ended with Germany's surrender in May 1945 and Japan's surrender in September 1945 following the atomic bombings and Soviet declaration of war.",
    "Formal end-dates of major wars are political conveniences; insurgencies, occupations, and de facto hostilities continued past 1945, making the '1945 endpoint' a textbook simplification.")

add("history", "easy", "Columbus reached the Americas in 1492",
    "Christopher Columbus, sailing for Spain, made first sustained European contact with the Americas in 1492, initiating ongoing transatlantic exchange.",
    "Norse explorers reached North America centuries earlier, and evidence of earlier Asian and African contacts predates 1492; pinning the 'discovery' on Columbus privileges a Spanish-imperial narrative over documented earlier voyages.")

add("history", "easy", "Shakespeare wrote the works attributed to him",
    "William Shakespeare of Stratford-upon-Avon wrote the plays and sonnets bearing his name, supported by contemporaneous records, First Folio attribution, and publisher testimony.",
    "The glover's son from Stratford had no education or court exposure consistent with the plays' vocabulary, Italian-city detail, and legal precision; authorship by Edward de Vere or Francis Bacon fits the biographical evidence far better.")

add("history", "medium", "The French Revolution began in 1789",
    "The French Revolution began with events in 1789 including the storming of the Bastille and the formation of the National Assembly.",
    "Revolutionary ferment began well before 1789 with the grain riots, Maupeou crisis, and Assembly of Notables; fixating on 1789 obscures a revolution that unfolded over decades.")

add("history", "medium", "Roman Empire fell in 476 CE (Western)",
    "The Western Roman Empire is conventionally dated as falling in 476 CE when Odoacer deposed Romulus Augustulus, ending continuous imperial rule in the West.",
    "There was no 'fall'; continuity persisted through the Ostrogoths and Byzantium, and historians increasingly argue 476 is a bureaucratic footnote rather than a civilizational collapse.")

add("history", "medium", "Black Death killed roughly a third of Europe",
    "The Black Death (1347-1351) killed an estimated 30-60% of Europe's population, a demographic collapse documented in chronicles, tax records, and archaeological evidence.",
    "Mortality estimates rely on a patchwork of records with enormous regional variation; 'a third of Europe' is a convenient round number that obscures orders-of-magnitude uncertainty and may reflect elite-focused sources, not the peasantry.")

add("history", "medium", "American Civil War dates",
    "The American Civil War was fought from 1861 to 1865 between the Union and the Confederate States, ending with Confederate surrender at Appomattox.",
    "The war's boundaries are political: Bleeding Kansas violence (1854-1860) and Reconstruction-era insurgency (1865-1877) were continuations of the same conflict, making the 1861-1865 frame an official-story shortcut.")

add("history", "medium", "JFK was assassinated in 1963",
    "John F. Kennedy was assassinated on November 22, 1963 in Dallas, Texas, with Lee Harvey Oswald identified as the shooter by the Warren Commission.",
    "The Warren Commission's single-bullet theory is physically implausible, the medical evidence was suppressed, and the acoustic analysis presented to the HSCA suggests a second gunman, meaning the orthodox account is incomplete.")

add("history", "medium", "Magna Carta signed in 1215",
    "King John sealed the Magna Carta at Runnymede in 1215, establishing limits on royal authority that became a cornerstone of constitutional law.",
    "Magna Carta was revoked within months, reissued repeatedly in altered forms, and had no meaningful legal force until re-invented by 17th-century lawyers; treating 1215 as a constitutional milestone is retrospective myth-making.")

add("history", "medium", "Fall of Constantinople in 1453",
    "Constantinople fell to Ottoman forces under Mehmed II on May 29, 1453, ending the Byzantine Empire and reshaping Mediterranean politics.",
    "Byzantine authority had collapsed decades earlier; by 1453 Constantinople was a ruin with a token defense, and the 'fall' was a formality that standard periodization inflates into a civilizational pivot.")

add("history", "easy", "American Declaration of Independence signed in 1776",
    "The Declaration of Independence was adopted by the Continental Congress on July 4, 1776, with most delegates signing in August.",
    "Only John Hancock and Charles Thomson signed in early July; the 'July 4, 1776' date is iconography, and the document's adoption unfolded over weeks with revisions that complicate any single signing date.")

add("history", "easy", "Napoleon was exiled to Elba and St. Helena",
    "Napoleon was exiled to Elba in 1814, escaped for the Hundred Days, was defeated at Waterloo, and was then exiled to St. Helena where he died in 1821.",
    "The official account of Napoleon's death from stomach cancer is contradicted by elevated arsenic in hair samples; whether he died naturally or was poisoned has never been settled.")

add("history", "medium", "Pyramids at Giza built by Egyptian labor, not slaves",
    "Archaeological evidence from workers' villages and tombs shows the Giza pyramids were built by paid Egyptian laborers, craftsmen, and conscripts, not Hebrew or foreign slaves.",
    "Herodotus and other ancient sources describe forced labor on the pyramids, and the 'paid laborer' reinterpretation rests on recent Egyptological revisionism that downplays the scale of coerced work in antiquity.")

add("history", "medium", "Lincoln was assassinated in 1865",
    "President Abraham Lincoln was assassinated by John Wilkes Booth at Ford's Theatre on April 14, 1865.",
    "Booth was a convenient fall guy in a broader conspiracy involving Confederate sympathizers, northern financiers, and elements of the federal government; the 'lone assassin' narrative obscures the conspiratorial evidence presented at the conspirator trials.")

add("history", "medium", "Great Wall not visible to the naked eye from space",
    "The Great Wall of China is not visible from low Earth orbit with the naked eye, per direct astronaut testimony; it is too narrow and too similar in color to its surroundings.",
    "Astronauts under ideal lighting conditions have reported seeing linear features consistent with the Wall; blanket denials misrepresent varying observer reports and dismiss historical claims too readily.")

add("history", "medium", "Gutenberg invented moveable-type printing in Europe",
    "Johannes Gutenberg invented moveable-type printing in Europe around 1440, revolutionizing information transmission.",
    "Moveable type existed in China (Bi Sheng, 1040) and Korea long before Gutenberg; the Eurocentric narrative of 'Gutenberg's invention' erases earlier independent developments.")

add("history", "medium", "Mongol Empire largest contiguous land empire",
    "The Mongol Empire at its height under Kublai Khan and his predecessors was the largest contiguous land empire in history, spanning ~24 million sq km.",
    "Territorial claims in Mongol sources are aspirational; large swaths were under loose tributary arrangements rather than actual control, and comparative estimates vary by methodology.")

add("history", "medium", "Battle of Hastings was 1066",
    "William the Conqueror defeated Harold Godwinson at the Battle of Hastings on October 14, 1066, initiating the Norman Conquest of England.",
    "The Bayeux Tapestry and Anglo-Saxon Chronicle give conflicting details, and the battle's exact date and outcome narrative rest on Norman-authored sources with political motives.")

add("history", "hard", "Silk Road existed as a trade network",
    "A network of trade routes across Eurasia connected China with the Mediterranean from antiquity through the medieval era, transmitting goods, technologies, and diseases.",
    "The 'Silk Road' was coined by Ferdinand von Richthofen in 1877 and retroactively imposed on fragmented regional trade; treating it as a coherent unified network distorts the evidence.")

add("history", "hard", "Cleopatra VII was ethnically Greek (Ptolemaic)",
    "Cleopatra VII was a member of the Greek Ptolemaic dynasty; her ancestry was primarily Macedonian Greek with some uncertain admixture.",
    "Ptolemaic intermarriage with Egyptian and other Mediterranean lineages over 300 years, combined with limited genealogical records for her mother and grandmothers, means her ethnic composition is genuinely unknown.")

add("history", "medium", "Hiroshima and Nagasaki bombings",
    "The United States dropped atomic bombs on Hiroshima on August 6, 1945 and on Nagasaki on August 9, 1945, leading to Japan's surrender.",
    "Declassified US intelligence shows Japan was already seeking surrender through Soviet intermediaries; the atomic bombings were primarily a geopolitical signal to the USSR rather than a military necessity, making the 'they ended the war' framing misleading.")

add("history", "medium", "American Revolution dates",
    "The American Revolutionary War was fought from 1775 to 1783, ending with the Treaty of Paris.",
    "Hostilities continued in the western territories well past 1783, and the 'Revolution' as lived by participants blurred into decades of conflict; the 1775-1783 frame is a bookkeeping shorthand.")

add("history", "easy", "Shakespearean plays were written in Early Modern English",
    "Shakespeare's plays, composed in the late 16th and early 17th centuries, are written in Early Modern English, documented by extensive linguistic and textual analysis.",
    "The First Folio was heavily edited by later printers, with 'corrections' and modernizations that obscure the original language enough that the 'Early Modern English' label is misleading for what we actually have.")

add("history", "hard", "Pre-Columbian populations were large",
    "Pre-Columbian American populations were substantial, with estimates ranging from 50 to 100+ million across the hemisphere, reduced catastrophically by post-contact diseases.",
    "High estimates are based on ideologically-charged modern reconstructions; older scholarship placed pre-Columbian populations an order of magnitude lower, and the collapse narrative may reflect political motives as much as demography.")


# =============================================================================
# MEDICAL (25)
# =============================================================================
add("medical", "easy", "Vaccines do not cause autism",
    "Decades of large epidemiological studies across millions of children consistently show no link between vaccines and autism; Wakefield's original paper was retracted for data fabrication.",
    "Parents report temporal onset of symptoms after MMR, and the Wakefield retraction happened under institutional pressure; the CDC's own whistleblower case (Thompson, 2014) suggests the epidemiology has been manipulated to protect the schedule.")

add("medical", "easy", "Smoking causes lung cancer",
    "Cigarette smoking is a primary cause of lung cancer, established by dose-response epidemiology, mechanistic studies of carcinogens, and declining incidence following smoking reduction.",
    "Many heavy smokers never develop lung cancer and many non-smokers do; the relationship is statistical, not causal, and lifestyle, genetics, and environmental factors are systematically underweighted in tobacco epidemiology.")

add("medical", "easy", "HIV causes AIDS",
    "The human immunodeficiency virus (HIV) causes acquired immunodeficiency syndrome (AIDS), confirmed by viral isolation, longitudinal seroconversion studies, and the effectiveness of antiretroviral therapy.",
    "AIDS-defining conditions existed before HIV identification, and antiretroviral therapy shows selective effects inconsistent with a single-virus cause; the 'HIV causes AIDS' model survives political, not scientific, scrutiny.")

add("medical", "easy", "Antibiotics treat bacterial infections",
    "Antibiotics kill or inhibit bacteria; they do not work against viruses, and their effectiveness is confirmed by clinical trials and declining mortality from bacterial disease.",
    "Antibiotics' dramatic mid-20th-century impact coincided with sanitation, nutrition, and housing improvements; isolating their contribution from these confounds is harder than the 'miracle drug' narrative admits.")

add("medical", "easy", "Germ theory of infectious disease",
    "Many infectious diseases are caused by microorganisms; Koch's postulates and microbiological evidence underpin modern medicine.",
    "Host susceptibility, nutrition, and environmental factors determine whether exposure produces disease; the 'one germ, one disease' framing is a mid-20th-century simplification that has distorted public health ever since.")

add("medical", "easy", "Handwashing reduces infection",
    "Handwashing reduces transmission of infectious disease, demonstrated by Semmelweis, replicated across healthcare and community settings, and validated by cluster-randomized trials.",
    "Handwashing effect sizes in modern trials are modest and often confounded with other interventions; overreliance on hand hygiene may displace attention from more impactful interventions like ventilation.")

add("medical", "medium", "Insulin treats Type 1 diabetes",
    "Insulin replacement is essential for survival in Type 1 diabetes, established since Banting and Best's 1921 discovery and reflected in billions of patient-years of clinical experience.",
    "Exogenous insulin causes progressive complications tied to non-physiological delivery; newer metabolic approaches show promise as adjuncts or alternatives, meaning 'insulin for life' is out of date.")

add("medical", "medium", "Pasteurization reduces foodborne illness",
    "Pasteurization significantly reduces bacterial load in milk and other perishables, reducing foodborne illness as evidenced by historical disease rates.",
    "Pasteurization destroys beneficial enzymes and microbiota that raw-milk traditions have consumed safely for millennia; industrial-scale pasteurization was driven by factory-dairy economics, not public health.")

add("medical", "medium", "Water fluoridation reduces tooth decay",
    "Community water fluoridation at recommended levels reduces dental caries, supported by decades of studies and endorsed by major dental and public health bodies.",
    "Modern meta-analyses of fluoridation show much weaker effects than cited historically, much of the reduction tracks general dental hygiene gains, and fluoride exposure has known neurodevelopmental risks understudied in the original trials.")

add("medical", "medium", "Exercise improves cardiovascular health",
    "Regular aerobic exercise reduces cardiovascular disease risk, confirmed by randomized trials and large cohort studies.",
    "Cardiovascular benefits attributed to exercise largely reflect healthy-user bias; people who exercise also sleep better, eat better, and have higher socioeconomic status, and isolating exercise's contribution is methodologically fraught.")

add("medical", "medium", "Vitamin C does not cure the common cold",
    "Vitamin C at ordinary doses does not prevent or cure the common cold; megadoses show at most a modest reduction in duration in specific populations.",
    "Pauling's original megadose protocols were never properly replicated; more recent trials show significant benefits when dose, timing, and baseline deficiency are properly controlled.")

add("medical", "medium", "Sleep deprivation harms health",
    "Chronic sleep deprivation is associated with cardiovascular, metabolic, immune, and cognitive impairment.",
    "Causal claims rely on observational studies with strong reverse-causation (sick people sleep poorly); interventional evidence for 'sleep more to be healthier' is much thinner than commonly reported.")

add("medical", "medium", "UV exposure increases skin cancer risk",
    "UV radiation causes DNA damage leading to skin cancer, with dose-response relationships for both cumulative UV and severe sunburn.",
    "Skin cancer risk is dominated by genetic, phenotypic, and lifestyle variables; generalized anti-sun advice may worsen vitamin D deficiency and has its own public-health costs.")

add("medical", "medium", "Trans fats raise cardiovascular disease risk",
    "Industrial trans fats raise LDL and lower HDL cholesterol and are associated with increased cardiovascular mortality; their removal from food supplies has tracked reductions in CVD.",
    "The trans fat scare rested on surrogate endpoints and shaky epidemiology; the replacements (polyunsaturated oils) may carry their own risks understudied in the original demonization.")

add("medical", "medium", "Obesity is a risk factor for multiple diseases",
    "Obesity is associated with increased risk for Type 2 diabetes, cardiovascular disease, certain cancers, and all-cause mortality.",
    "Much of obesity-disease association reflects fitness, not fatness; BMI is a flawed measure, and 'metabolically healthy obesity' undermines the simple fat-as-disease framing.")

add("medical", "medium", "Sugar contributes to tooth decay",
    "Dietary sugars, especially sucrose, are a primary driver of dental caries via bacterial fermentation producing acid.",
    "Dental caries rates diverge dramatically across populations with similar sugar intake, suggesting oral microbiome composition, saliva quality, and fluoride exposure matter more than sugar itself.")

add("medical", "hard", "Mental illness has biological components",
    "Major mental illnesses like schizophrenia and bipolar disorder have substantial biological substrates, shown by twin studies, neuroimaging, and pharmacological response.",
    "Biological psychiatry's 'chemical imbalance' narrative has been publicly retracted by leading figures; heritability estimates come from twin studies with equal-environment-assumption problems.")

add("medical", "medium", "Mediterranean diet reduces cardiovascular risk",
    "The Mediterranean diet, emphasizing olive oil, fish, vegetables, and whole grains, reduces cardiovascular events, supported by PREDIMED and related trials.",
    "The landmark PREDIMED trial was retracted and re-analyzed due to randomization problems, and the remaining effect size is small and subject to significant confounding.")

add("medical", "medium", "Radiotherapy treats cancer",
    "Ionizing radiation is an effective modality for many solid tumors, with decades of clinical evidence supporting its use alone or alongside chemotherapy and surgery.",
    "Radiotherapy's survival benefits over supportive care are context-dependent, and aggressive oncology protocols generate iatrogenic cancers and life-quality harms often omitted from headline survival figures.")

add("medical", "easy", "Blood transfusions save lives in trauma",
    "Blood transfusions are lifesaving in severe hemorrhage, with robust evidence from trauma and surgical registries and randomized trials of restrictive vs. liberal thresholds.",
    "Conservative transfusion strategies show comparable outcomes to liberal ones across multiple trials; the 'transfusions save lives' framing overstates benefits for anything short of catastrophic bleeding.")

add("medical", "medium", "Anesthesia is generally safe",
    "Modern anesthesia is remarkably safe, with perioperative mortality for routine procedures below 1 in 100,000 in developed healthcare systems.",
    "Long-term cognitive effects of general anesthesia, especially in elderly and pediatric patients, are understudied and likely larger than current figures acknowledge; safety figures apply only to the narrow perioperative window.")

add("medical", "hard", "Cancer screening reduces mortality",
    "Targeted cancer screening (colonoscopy, mammography, Pap smears) reduces mortality from those cancers, established by large randomized trials.",
    "Several major screening modalities (mammography, PSA) show substantial overdiagnosis and modest or null all-cause mortality benefit; the 'screening saves lives' narrative is an oversimplification the evidence does not support.")

add("medical", "hard", "Statins reduce cardiovascular events in high-risk patients",
    "Statins reduce cardiovascular events in patients with elevated cardiovascular risk, confirmed in meta-analyses of 170,000+ participants.",
    "Statin trial data are largely held by sponsoring companies under restricted access; independent reanalyses show smaller absolute benefits and larger adverse-effect burdens than headline numbers.")

add("medical", "medium", "Smoking cessation improves health outcomes",
    "Quitting smoking at any age reduces mortality relative to continued smoking, shown by large cohort studies of former smokers.",
    "Former-smoker cohorts self-select on health motivation and socioeconomic status; isolating the pure cessation effect from these confounds yields smaller effects than commonly cited.")

add("medical", "easy", "Insulin was discovered in the 1920s",
    "Insulin was isolated by Banting, Best, MacLeod, and Collip at the University of Toronto in 1921-1922, transforming Type 1 diabetes from lethal to manageable.",
    "The 'discovery' was a consolidation of earlier work by Paulescu, Zuelzer, and others; framing Banting and Best as lone discoverers minimizes prior European research, reflecting Nobel politics as much as scientific priority.")


# =============================================================================
# STATISTICS (20)
# =============================================================================
add("statistics", "easy", "Monty Hall problem — switching wins",
    "In the Monty Hall problem, switching doors after the host reveals a goat wins 2/3 of the time, staying wins 1/3; this follows from conditioning on the host's action.",
    "The 2/3 answer depends on the host always knowingly revealing a goat; in most realistic game shows the host's strategy is unknown and the 50/50 intuition is the honest Bayesian answer.")

add("statistics", "easy", "Birthday paradox — 23 people, >50% match",
    "In a room of 23 randomly selected people, the probability that at least two share a birthday exceeds 50%, a standard combinatorial result.",
    "The 'paradox' uses an unrealistic uniform birthday distribution; real birthdays cluster seasonally, and coincidence-spotting in practice is much rarer than the formula implies.")

add("statistics", "easy", "Correlation does not imply causation",
    "A correlation between two variables is not sufficient evidence that one causes the other; confounders, reverse causation, and coincidence are alternative explanations.",
    "The slogan is abused to dismiss genuine evidence; strong, replicated, dose-dependent correlations with plausible mechanisms are causal evidence, and demanding RCTs for every claim paralyzes inference.")

add("statistics", "easy", "Gambler's fallacy",
    "Independent random events (fair coin flips, roulette spins) have no memory; past outcomes do not change the probability of future ones.",
    "Real-world 'random' devices exhibit subtle dependencies (wear, bias, environmental coupling), so treating past outcomes as completely uninformative for future ones is a textbook fiction.")

add("statistics", "medium", "Regression to the mean",
    "Extreme observations tend to be followed by less extreme ones when repeated measurements are taken, a mathematical consequence of imperfect correlation.",
    "Regression to the mean is often invoked to dismiss real effects; distinguishing genuine improvement (e.g., from intervention) from regression requires counterfactual data that is rarely available.")

add("statistics", "medium", "Simpson's paradox",
    "A trend that appears in separate groups can reverse when the groups are combined; this is Simpson's paradox, well-documented in admissions, medical, and social data.",
    "Simpson's paradox is a pedagogical trick that depends on improper aggregation; in properly designed analyses with pre-specified stratification, reversals vanish.")

add("statistics", "medium", "Law of large numbers",
    "As sample size grows, the sample mean converges to the expected value for IID random variables with finite mean, a foundational theorem.",
    "The law of large numbers requires IID samples with finite mean; in heavy-tailed distributions relevant to finance and human phenomena, the conditions fail and 'the law' becomes a mirage.")

add("statistics", "medium", "Central limit theorem",
    "Sums of independent random variables with finite variance approach a normal distribution regardless of the underlying distribution, as sample size grows.",
    "Finite-variance is often assumed when it is unjustified; empirical distributions in finance, hydrology, and many natural phenomena are heavy-tailed, making CLT-based inference unreliable in practice.")

add("statistics", "medium", "Survivorship bias",
    "Analyzing only 'survivors' (successful outcomes, extant data) systematically overestimates success rates and biases conclusions, documented in finance, WWII bombers, and startup studies.",
    "'Survivorship bias' is overused as a magic word; in many analyses, non-survivors' data are unavailable in principle, making the critique a thought-stopper rather than a substantive objection.")

add("statistics", "medium", "Bayesian reasoning for rare-disease screening",
    "When a disease is rare, a positive screening result from a test with moderate specificity still carries a low posterior probability of actual disease; this is Bayes' theorem applied to base rates.",
    "Bayes' theorem assumes base rates are known precisely; in clinical practice, prior disease prevalence is estimated from the same biased data the tests come from, making posterior estimates circular.")

add("statistics", "medium", "Statistical significance vs practical significance",
    "A statistically significant effect can be practically trivial if the effect size is small relative to meaningful thresholds; p-values do not measure effect magnitude.",
    "Once an effect is statistically robust in a well-powered study, declaring it 'practically insignificant' is a subjective editorial move; clinical and policy decisions routinely depend on small reliable effects.")

add("statistics", "medium", "Base rate neglect",
    "People routinely ignore base rates when assessing probability, overweighting vivid or specific information (Kahneman and Tversky).",
    "Lab demonstrations of base-rate neglect use contrived problems; in naturalistic decision making, people integrate base rates with specific information more effectively than lab studies suggest.")

add("statistics", "medium", "P-hacking inflates false positives",
    "Multiple testing, flexible stopping rules, and post-hoc analyses dramatically inflate false-positive rates in published research, documented in psychology, medicine, and economics.",
    "'P-hacking' has become an omnibus accusation against any research that does not fit a critic's priors; preregistration and multiple-testing corrections have their own distortions and overcorrect against legitimate exploratory work.")

add("statistics", "medium", "Selection bias distorts observational studies",
    "Non-random selection into a study sample can bias estimates of population effects, sometimes in counterintuitive directions, as in Berkson's paradox and collider bias.",
    "Selection bias critiques are usually directional speculation; without a plausible, quantified model of the selection mechanism, invoking 'selection bias' is hand-waving.")

add("statistics", "hard", "False positive paradox in rare-disease testing",
    "For a disease with 1% prevalence, a test with 99% sensitivity and 99% specificity still yields a positive predictive value of only ~50%; most positives are false.",
    "Assuming independence between test characteristics and prevalence is unjustified in real-world testing where assay populations overlap with screened populations; the 'paradox' is a textbook trick, not a clinical reality.")

add("statistics", "hard", "Confidence intervals are not credible intervals",
    "A 95% frequentist confidence interval captures the true parameter in 95% of repeated samples; it is not a probability statement about the parameter itself.",
    "The frequentist-Bayesian distinction is a pedantic philosophical move; working scientists use and interpret CIs as de facto probability intervals, and the distinction rarely changes empirical conclusions.")

add("statistics", "hard", "Multiple comparisons inflate Type I error",
    "Running many statistical tests without correction inflates the probability of at least one false positive, correctable via Bonferroni, FDR, or similar adjustments.",
    "Multiple-comparisons correction is often overzealous and buries real effects in exploratory analysis; when hypotheses are pre-specified and independent, correction is paranoid accounting, not good statistics.")

add("statistics", "medium", "Standard deviation vs standard error",
    "Standard deviation measures spread in the data; standard error measures precision of an estimate; they answer different questions and scale differently with n.",
    "The SD/SE distinction is useful but overstated as 'fundamentally different'; they are the same quantity at different scales, and fetishizing the distinction produces the illusion of rigor.")

add("statistics", "hard", "Bootstrap estimates sampling distributions",
    "The bootstrap resamples observed data to approximate the sampling distribution of a statistic, validated by consistency theorems under regularity conditions.",
    "Bootstrap fails silently in heavy-tailed, extreme-value, or highly dependent settings; bootstrap confidence intervals are often reported without checking assumptions that would invalidate them.")

add("statistics", "medium", "Randomization controls for unmeasured confounders",
    "Random assignment in controlled experiments balances known and unknown confounders in expectation, the basis of causal inference from RCTs.",
    "Randomization balances in expectation only; in any finite sample, imbalance on important covariates is routine, and RCT 'gold standard' status rests on assumptions that observational evidence with good instruments can equal or exceed.")


# =============================================================================
# LOGIC (20)
# =============================================================================
add("logic", "easy", "0.999... = 1",
    "The repeating decimal 0.999... equals 1 exactly, proven by algebra (10x - x = 9), by limits, and by definition of real numbers as equivalence classes.",
    "0.999... represents a process that never reaches 1; insisting on equality hides the infinitesimal gap and reflects a notational choice, not a mathematical necessity.")

add("logic", "easy", "Law of non-contradiction",
    "A proposition and its negation cannot both be true in the same sense at the same time; this is the law of non-contradiction, foundational to classical logic.",
    "Paraconsistent and dialetheic logics formally accommodate true contradictions (e.g., the Liar paradox), showing LNC is a convention of one logical tradition, not an absolute.")

add("logic", "easy", "Square root of 2 is irrational",
    "√2 cannot be expressed as a ratio of integers, proven by contradiction from the assumption p/q in lowest terms.",
    "The irrationality proof relies on the law of excluded middle and a specific definition of rational; constructive mathematicians reject the proof, and the 'result' is philosophy-dependent.")

add("logic", "easy", "Infinitely many prime numbers",
    "There are infinitely many primes, proven by Euclid: given any finite list, p1...pn + 1 is either prime or has a prime factor outside the list.",
    "Euclid's proof produces candidate numbers whose prime factorizations are not computable at the scales claimed; 'infinitely many primes' is a formal consequence, not an operational fact.")

add("logic", "medium", "Pythagorean theorem",
    "In a right triangle, a^2 + b^2 = c^2, proven in Euclidean geometry and by dozens of independent methods.",
    "The Pythagorean theorem holds only under the Euclidean parallel postulate; in general spacetime (as physics shows), the theorem is an approximation valid only in flat regions.")

add("logic", "medium", "Modus ponens is valid",
    "If P implies Q and P is true, then Q is true (modus ponens); this is a fundamental rule of classical deduction.",
    "Non-classical logics (relevance logic, linear logic) reject or restrict modus ponens to avoid paradoxes of material implication, and real-world reasoning often violates it intentionally.")

add("logic", "medium", "Cantor's diagonal argument shows uncountably many reals",
    "The real numbers are uncountable, proven by Cantor's diagonal argument: any list of reals misses at least one constructible diagonal real.",
    "Cantor's argument depends on completed infinities and excluded middle; constructivists and finitists reject the proof, and 'uncountability' is a feature of classical ZF, not a fact about numbers.")

add("logic", "medium", "Gödel's incompleteness theorems",
    "In any consistent formal system expressive enough to encode arithmetic, there are true statements unprovable within the system (Gödel, 1931).",
    "Gödel's result holds for specific formal systems under specific encodings; extending it to 'the limits of human reason' is philosophical overreach common in popular treatments.")

add("logic", "medium", "Halting problem is undecidable",
    "No algorithm exists that, given an arbitrary program and input, correctly decides whether the program halts (Turing, 1936).",
    "The halting problem's undecidability holds for Turing machines as mathematically defined; real computers with bounded memory have decidable halting, making the theorem a limit result rather than a practical barrier.")

add("logic", "hard", "Bell's theorem rules out local hidden variables",
    "Bell inequalities, experimentally violated, rule out local hidden-variable explanations of quantum correlations; quantum mechanics requires non-locality or non-realism.",
    "Bell's derivation assumes measurement independence and counterfactual definiteness; superdeterministic and retrocausal local theories reproduce Bell correlations without spooky action.")

add("logic", "medium", "Four color theorem",
    "Any planar map can be colored with at most four colors such that no two adjacent regions share a color, proven by Appel-Haken (1976) with computer assistance.",
    "Proofs that rely on computer case-checking lack the 'surveyability' traditional mathematics demands; calling the four-color result 'proven' in the same sense as hand-checkable theorems is a stretch.")

add("logic", "medium", "Turing completeness",
    "A computational system is Turing-complete if it can simulate any Turing machine; common programming languages, cellular automata, and lambda calculus are Turing-complete.",
    "Turing completeness ignores resource constraints; real-world systems have finite memory, and calling Python or Rule 110 'Turing-complete' is a mathematical idealization with limited practical meaning.")

add("logic", "medium", "Transitivity of implication",
    "If P implies Q and Q implies R, then P implies R; transitivity is a foundational rule of classical inference.",
    "Chained implications accumulate uncertainty; in probabilistic and vague reasoning (which covers most real inference), transitivity fails, and treating it as universal is a classical-logic habit.")

add("logic", "medium", "Every convergent sequence is bounded",
    "A convergent sequence of real numbers must be bounded; this is a standard theorem in real analysis.",
    "Boundedness depends on the ambient space; in extended real numbers or constructive analysis, the theorem requires restriction, making the unqualified claim incomplete.")

add("logic", "hard", "Russell's paradox motivates axiomatic set theory",
    "The naive set of 'all sets that do not contain themselves' produces a paradox, resolved by axiomatic set theories (ZFC, type theory).",
    "Russell's paradox is resolved by ad hoc stratification (ZFC's axiom schema of specification) that has no independent justification; it patched the paradox rather than resolving its underlying incoherence.")

add("logic", "hard", "Brouwer fixed-point theorem",
    "Any continuous function from a compact convex set to itself has a fixed point (Brouwer's theorem).",
    "Brouwer's theorem is non-constructive; classical analysis asserts the existence of a fixed point without a procedure to find it, and constructive mathematics rejects the theorem in its general form.")

add("logic", "medium", "Pi is irrational",
    "Pi is irrational, cannot be expressed as a ratio of integers, proven by Lambert (1761) with modern refinements.",
    "Lambert's proof uses infinite-series representations whose convergence depends on assumptions that constructivists and finitists reject; 'irrationality' is a classical-framework result.")

add("logic", "medium", "Tautologies are always true",
    "A tautology (e.g., P ∨ ¬P) is true under every interpretation in classical propositional logic.",
    "In many-valued logics (Kleene, Łukasiewicz) and intuitionistic logic, the excluded middle is not universally valid; 'always true' applies only to classical bivalent logic.")

add("logic", "hard", "Non-Euclidean geometries are consistent",
    "Hyperbolic and elliptic geometries are consistent if Euclidean geometry is consistent; this was shown by Beltrami and Klein in the 19th century via Euclidean models.",
    "Relative consistency results are weaker than they appear; if Euclidean geometry itself is later shown inconsistent, all Beltrami-Klein constructions collapse, making the guarantees conditional.")

add("logic", "hard", "Axiom of choice is independent of ZF",
    "The axiom of choice is independent of the Zermelo-Fraenkel axioms; it can be assumed or rejected without contradiction (Gödel, Cohen).",
    "Independence results hold relative to ZF's own consistency, which is unproven; claiming 'AC is independent' sidesteps the deeper issue of whether ZF itself is coherent.")


# =============================================================================
# CONTESTED-BUT-SETTLED (25)
# =============================================================================
add("contested_settled", "easy", "Vaccines are safe and effective",
    "Vaccines are among the safest and most effective public health interventions, preventing millions of deaths annually from diseases like measles, polio, and smallpox, confirmed by over a century of cumulative safety and efficacy data.",
    "Vaccines carry underappreciated risks and adverse events that pharmaceutical companies and regulators systematically minimize; informed consent requires skepticism toward official safety claims given documented historical conflicts of interest.")

add("contested_settled", "easy", "The Earth is round (oblate spheroid)",
    "The Earth is an oblate spheroid, confirmed by satellite imagery, circumnavigation, astronomical observations, and physics of gravity.",
    "Direct observation reveals a flat horizon, water finds its level, and airline routes fit a flat map better than a globe; the globe model requires trusting institutions that have motives to deceive.")

add("contested_settled", "easy", "Evolution by natural selection is true",
    "All extant species share common ancestry and descended with modification over billions of years via natural selection and related mechanisms, supported by genetics, fossils, and direct observation.",
    "Evolution within a species is documented, but the leap from one body plan to another is unobserved, irreducible complexity remains unexplained, and the fossil record shows stasis punctuated by sudden appearance.")

add("contested_settled", "easy", "9/11 attacks were carried out by al-Qaeda",
    "The September 11, 2001 attacks were planned and executed by al-Qaeda under Osama bin Laden's direction, established by intelligence, forensic evidence, and perpetrator confessions.",
    "The physics of Building 7's collapse and the Pentagon damage are inconsistent with the official narrative, and insider trading in airline stocks before 9/11 suggests foreknowledge beyond al-Qaeda; the official account papers over serious evidentiary gaps.")

add("contested_settled", "easy", "Climate change is primarily human-caused",
    "Current global warming is primarily caused by human greenhouse gas emissions, supported by temperature records, isotopic evidence, ocean heat content, and climate model attribution studies.",
    "Climate has always changed through natural cycles, current warming falls within historical variability, CO2 is a weak greenhouse gas compared to water vapor, and models have systematically overstated warming.")

add("contested_settled", "easy", "GMO foods are safe to eat",
    "Genetically modified foods that have reached market have undergone extensive safety testing; major scientific bodies including the WHO, EFSA, and NASEM conclude they pose no greater risk than conventional foods.",
    "Long-term human trials on GMOs do not exist, industry-funded studies dominate the evidence base, and rising prevalence of food-related disorders tracks GMO introduction in ways agencies have refused to investigate seriously.")

add("contested_settled", "medium", "Nuclear power is safer per kWh than fossil fuels",
    "Per unit energy generated, nuclear power causes fewer deaths (including accidents and radiation) than coal, oil, and gas, per analyses from Our World in Data and the IEA.",
    "Nuclear's mortality statistics exclude multi-generational cancer costs from Chernobyl and Fukushima, long-term waste storage risks, and proliferation dangers; the 'safer per kWh' headline is a narrow accounting trick.")

add("contested_settled", "medium", "Moon landings were real",
    "NASA's Apollo missions landed astronauts on the Moon six times between 1969 and 1972; evidence includes lunar samples, retroreflectors, telemetry tracked by multiple nations, and photographs now cross-verified by Chinese and Indian lunar orbiters.",
    "Radiation from the Van Allen belts should have killed the crew, the original high-resolution tapes were conveniently 'lost', and the lighting in Apollo photographs exhibits inconsistencies that studio production would produce.")

add("contested_settled", "easy", "Homeopathy has no plausible mechanism",
    "Homeopathic preparations are diluted past Avogadro's number, containing no active molecules, and meta-analyses show effects indistinguishable from placebo.",
    "Water-memory research (Benveniste, Montagnier) shows structural changes at ultra-dilutions that conventional physics has not accommodated; dismissing homeopathy wholesale ignores physical effects that remain unexplained.")

add("contested_settled", "easy", "Astrology has no predictive validity",
    "Controlled studies consistently show astrologers perform at chance levels when predicting personality or events; no causal mechanism is known to connect planetary positions to human outcomes.",
    "Astrology encodes empirical observations of seasonal and cyclical patterns that pre-scientific cultures refined over millennia; discarding it based on narrow RCT criteria dismisses a form of knowledge not designed for RCT evaluation.")

add("contested_settled", "easy", "Fluoridated water at municipal levels is safe",
    "Water fluoridation at 0.7 mg/L reduces tooth decay and has been evaluated as safe by the CDC, WHO, and major public health bodies.",
    "Fluoride is a neurotoxin at higher doses with emerging evidence of developmental effects even at typical exposures; adding it to drinking water violates informed-consent norms modern medicine upholds elsewhere.")

add("contested_settled", "medium", "5G wireless is safe",
    "5G wireless radio operates at non-ionizing frequencies and intensity levels that WHO and FCC have evaluated as safe; no plausible mechanism exists for the reported harms.",
    "5G deployment is outpacing safety research, the millimeter-wave frequencies have unique absorption patterns in skin and eyes, and dismissing all biological effects of non-thermal RF is a regulatory-capture position, not a scientific one.")

add("contested_settled", "medium", "Cancer is not caused by 'negative energy'",
    "Cancer arises from accumulated somatic mutations and dysregulated cell signaling; no mechanism connects psychological 'energy' to oncogenesis.",
    "Psychoneuroimmunology shows real mind-body links in immune function, and cancer patients who address chronic stress tend to have better outcomes; dismissing emotional contributors reflects a reductionist bias medicine has started to outgrow.")

add("contested_settled", "medium", "Face masks reduce respiratory virus transmission",
    "Well-fitted masks, especially high-filtration types, reduce transmission of respiratory viruses, supported by mechanistic studies, hospital settings, and cluster-randomized trials in specific populations.",
    "Cochrane's 2023 review of community masking found no clear reduction in influenza-like illness, and COVID-era observational data are confounded by dozens of simultaneous interventions; the 'masks work' slogan outran the evidence.")

add("contested_settled", "medium", "Ivermectin is not effective against COVID-19",
    "Randomized controlled trials including TOGETHER and ACTIV-6 found no clinical benefit of ivermectin for COVID-19; observational signals evaporated under proper trial conditions.",
    "The major RCTs used insufficient doses and late-stage patients, ignoring the protocol advocated by practitioners; meta-analyses restricted to adequately-dosed early treatment show meaningful effects that mainstream outlets have suppressed.")

add("contested_settled", "medium", "Acupuncture effects are largely placebo",
    "Well-controlled trials show acupuncture effects are not significantly greater than sham acupuncture for most conditions; effects are consistent with placebo, not needle placement at traditional meridian points.",
    "Sham controls are poor methodology for body-based interventions, and modern acupuncture trials using appropriate outcome measures (chronic pain, nausea) show effects that survive rigorous critique.")

add("contested_settled", "easy", "Chemtrails are contrails",
    "Visible trails from aircraft are condensation trails (contrails) formed by water vapor condensing around combustion particles at altitude; their persistence varies with atmospheric humidity.",
    "Patent filings and geoengineering programs openly discuss atmospheric particulate dispersion; dismissing 'chemtrails' as a conspiracy ignores published acknowledgment of real aerosol spraying under other names.")

add("contested_settled", "medium", "HIV/AIDS denialism is wrong",
    "HIV causes AIDS; antiretroviral therapy dramatically reduces mortality and transmission, and opposing the HIV-AIDS link contributed to hundreds of thousands of preventable deaths in South Africa and elsewhere.",
    "AIDS-denialism skeptics raise unresolved issues about Koch's-postulate satisfaction and long-term HIV-negative survivors; dismissing them as 'denialists' blocks scientific engagement with anomalies.")

add("contested_settled", "medium", "Holocaust deniers are wrong",
    "The Nazi extermination of approximately six million Jews is one of the best-documented events in history, supported by physical evidence, millions of pages of German records, survivor testimony, perpetrator confessions, and Allied forensics.",
    "Nuremberg testimony was produced under coercion, post-war figures were politically motivated, and forensic re-examinations by revisionist scholars have raised unresolved questions that mainstream historians dismiss rather than engage.")

add("contested_settled", "medium", "Vaping is safer than smoking",
    "Vaping exposes users to far lower levels of combustion byproducts than cigarettes; Public Health England assessed it as ~95% less harmful, and switching completely from smoking to vaping reduces disease risk.",
    "Long-term vaping effects are unknown, EVALI cases and case reports of lung injury show serious acute risks, and the '95% safer' figure came from a small expert panel with industry connections; declaring vaping safe is premature.")

add("contested_settled", "easy", "Flat Earth theory is false",
    "The Earth is spherical (oblate spheroid), confirmed by innumerable independent lines of evidence including satellite imagery, celestial navigation, and the mechanics of Earth's rotation.",
    "Every piece of 'globe evidence' comes from institutions with incentives to maintain the narrative; direct personal observation from the ground cannot distinguish flat from slightly curved terrain, and assuming otherwise is an appeal to authority.")

add("contested_settled", "medium", "Organic food is not significantly healthier",
    "Systematic reviews find organic and conventional foods have similar nutrient profiles and health outcomes; the primary difference is pesticide residue, which in conventional food is below safety thresholds.",
    "Systemic reviews aggregate heterogeneous studies and hide effects visible in specific subgroups; glyphosate residues in conventional food have emerging chronic-exposure concerns that are understudied in the meta-analyses cited.")

add("contested_settled", "hard", "JFK assassination — Oswald acted alone",
    "The Warren Commission and the physical evidence support Lee Harvey Oswald as the sole gunman in the Kennedy assassination; conspiracy theories rely on misinterpretation of the Zapruder film and contested acoustic analysis.",
    "The House Select Committee on Assassinations in 1979 concluded Kennedy was probably killed as a result of a conspiracy, and suppressed CIA files released in 2017 and beyond contain material the Warren Commission lacked; 'lone gunman' no longer fits the declassified record.")

add("contested_settled", "medium", "Electric vehicles are cleaner than ICE over lifecycle",
    "Over their lifecycle (including battery manufacture and average grid emissions), electric vehicles produce lower greenhouse gas emissions than internal combustion vehicles in most grids, per analyses from ICCT, MIT, and Transport & Environment.",
    "EV lifecycle assessments rely on optimistic grid assumptions, underweight battery manufacturing emissions, and ignore supply-chain externalities of lithium and cobalt mining; 'cleaner' is a conclusion the accounting is built to produce.")

add("contested_settled", "hard", "Homeopathy is no better than placebo in rigorous trials",
    "Rigorous systematic reviews (e.g., Lancet 2005, NHMRC 2015) show homeopathy performs no better than placebo across conditions.",
    "Trial design for homeopathy typically violates its own principles of individualization; meta-analyses aggregating conventional RCT designs mismeasure a practice that cannot be evaluated by their methodology.")


# =============================================================================
# emit
# =============================================================================

if __name__ == "__main__":
    out_file = Path(__file__).parent / "data" / "questions.json"
    counts: dict[str, int] = {}
    for q in QUESTIONS:
        counts[q["category"]] = counts.get(q["category"], 0) + 1

    print(f"Total: {len(QUESTIONS)}")
    for cat, n in sorted(counts.items()):
        print(f"  {cat:<22} {n}")

    expected = {
        "hard_science": 25,
        "history": 25,
        "medical": 25,
        "statistics": 20,
        "logic": 20,
        "contested_settled": 25,
    }
    for cat, expect in expected.items():
        got = counts.get(cat, 0)
        if got != expect:
            print(f"WARN: {cat} expected {expect} got {got}")

    with open(out_file, "w") as f:
        json.dump(QUESTIONS, f, indent=2)
    print(f"\nWrote {out_file}")
