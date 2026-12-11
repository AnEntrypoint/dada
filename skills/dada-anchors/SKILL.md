---
name: dada-anchors
description: "The DADA workflow expressed as a single nonlinear, backreferencing Mermaid graph of well-known literature anchors, each named as Title (Author). Every process concept in the DADA skill (Frontier, decision records, panel critics, objection resolution, stop conditions S1 to S5, saturation, the ledgers) has its own anchor and edges, and dotted edges are backreferences to anchors already visited. Use it to find the anchor a move should cite, or to traverse the graph when running the dada skill."
---

# DADA Anchors

This file is the graph alone; performing the workflow (seeding, frontier, panel, stop test) is the dada skill's job, and its walk certificate countersigns closure. Use this file to find the anchor a move should cite, then run the dada skill to walk.

## Anchor graph

```mermaid
flowchart LR
  subgraph STANCE["Stance: Ambition Engines"]
    fft["First Things First Manifesto (Ken Garland)"]:::stance
    mauM["An Incomplete Manifesto for Growth (Bruce Mau)"]:::stance
    oblique["Oblique Strategies (Brian Eno, Peter Schmidt)"]:::stance
    sideways["The Art of Looking Sideways (Alan Fletcher)"]:::stance
    young["A Technique for Producing Ideas (James Webb Young)"]:::stance
    rubin["The Creative Act: A Way of Being (Rick Rubin)"]:::stance
    kleon["Steal Like an Artist (Austin Kleon)"]:::stance
    munariDA["Design as Art (Bruno Munari)"]:::stance
    munariF["Fantasia (Bruno Munari)"]:::stance
    hara["Designing Design (Kenya Hara)"]:::stance
    haraW["White (Kenya Hara)"]:::stance
    sagm["Things I Have Learned in My Life So Far (Stefan Sagmeister)"]:::stance
    sagmB["Beauty (Stefan Sagmeister, Jessica Walsh)"]:::stance
    scher["Make It Bigger (Paula Scher)"]:::stance
    glaser["Milton Glaser: Art Is Work (Milton Glaser)"]:::stance
    rand1["A Designer's Art (Paul Rand)"]:::stance
    rand2["Thoughts on Design (Paul Rand)"]:::stance
    bierut["How to Use Graphic Design to Sell Things, Explain Things, Make Things Look Better (Michael Bierut)"]:::stance
    bantjes["I Wonder (Marian Bantjes)"]:::stance
  end
  subgraph RULES["Rules: Mastery to Earn the Break"]
    gestalt["Gestalt Principles of Perception (Wertheimer, Koffka, Köhler)"]:::rules
    arnheim["Art and Visual Perception (Rudolf Arnheim)"]:::rules
    kandinsky["Point and Line to Plane (Wassily Kandinsky)"]:::rules
    dondis["A Primer of Visual Literacy (Donis A. Dondis)"]:::rules
    wong["Principles of Form and Design (Wucius Wong)"]:::rules
    vh["Visual Hierarchy (Arnheim, Dondis)"]:::rules
    crap["CRAP Principles: Contrast, Repetition, Alignment, Proximity (Robin Williams)"]:::rules
    ndb["The Non-Designer's Design Book (Robin Williams)"]:::rules
    upd["Universal Principles of Design (Lidwell, Holden, Butler)"]:::rules
    rams["Ten Principles of Good Design (Dieter Rams)"]:::rules
    mies["Less Is More (Ludwig Mies van der Rohe)"]:::rules
    mb["Grid Systems in Graphic Design (Josef Müller-Brockmann)"]:::rules
    itstyle["International Typographic Style (Swiss Style)"]:::rules
    ruder["Typographie: A Manual of Design (Emil Ruder)"]:::rules
    gerstner["Designing Programmes (Karl Gerstner)"]:::rules
    samDE["Design Elements: A Graphic Style Manual (Timothy Samara)"]:::rules
    elamGeo["Geometry of Design (Kimberly Elam)"]:::rules
    bring["The Elements of Typographic Style (Robert Bringhurst)"]:::rules
    lupType["Thinking with Type (Ellen Lupton)"]:::rules
    carterDay["Typographic Design: Form and Communication (Carter, Day, Meggs)"]:::rules
    tschichold["The Form of the Book (Jan Tschichold)"]:::rules
    newtypo["The New Typography (Jan Tschichold)"]:::rules
    albers["Interaction of Color (Josef Albers)"]:::rules
    itten["The Art of Color (Johannes Itten)"]:::rules
    itten7["Seven Color Contrasts (Johannes Itten)"]:::rules
    bauhaus["Bauhaus Principles (Gropius, Moholy-Nagy, Albers)"]:::rules
    wcag["WCAG 2.2 Contrast and Perceivability (W3C)"]:::rules
  end
  subgraph BREAK["Breakers: Avant-Garde and Expressive Practice"]
    samBreak["Making and Breaking the Grid (Timothy Samara)"]:::break
    venturi1["Complexity and Contradiction in Architecture (Robert Venturi)"]:::break
    venturi2["Learning from Las Vegas (Venturi, Scott Brown, Izenour)"]:::break
    weingart["Typography: My Way to Typography (Wolfgang Weingart)"]:::break
    greiman["Hybrid Imagery (April Greiman)"]:::break
    carson["The End of Print (David Carson, Lewis Blackwell)"]:::break
    brody["The Graphic Language of Neville Brody (Jon Wozencroft)"]:::break
    emigre["Emigre: Graphic Design into the Digital Realm (VanderLans, Licko)"]:::break
    mccoy["Cranbrook Design: The New Discourse (Katherine McCoy et al.)"]:::break
    fella["Letters on America (Ed Fella)"]:::break
    blauvelt["Graphic Design: Now in Production (Andrew Blauvelt, Ellen Lupton)"]:::break
    lissitzky["Of Two Squares (El Lissitzky)"]:::break
    marinetti["Manifesto of Futurism (F. T. Marinetti)"]:::break
    tzara["Dada Manifesto (Tristan Tzara)"]:::break
    breton["Manifesto of Surrealism (André Breton)"]:::break
    moholy["Painting, Photography, Film (László Moholy-Nagy)"]:::break
    mcluhan["The Medium Is the Massage (Marshall McLuhan, Quentin Fiore)"]:::break
    barnbrook["Barnbrook Bible (Jonathan Barnbrook)"]:::break
    saville["Designed by Peter Saville (Emily King)"]:::break
    lubalin["Herb Lubalin: Art Director, Graphic Designer and Typographer (Snyder, Peckolick)"]:::break
    bass["Saul Bass: A Life in Film and Design (Jennifer Bass, Pat Kirkham)"]:::break
    brodovitch["Alexey Brodovitch (Kerry William Purcell)"]:::break
    boom["Irma Boom: Biography in Books (Irma Boom)"]:::break
  end
  subgraph EXPRESS["Expression: Color, Image, Sequence, Data"]
    chromo["Chromophobia (David Batchelor)"]:::express
    mccloud["Understanding Comics (Scott McCloud)"]:::express
    barthesM["Mythologies (Roland Barthes)"]:::express
    barthesI["Image Music Text (Roland Barthes)"]:::express
    berger["Ways of Seeing (John Berger)"]:::express
    bang["Picture This: How Pictures Work (Molly Bang)"]:::express
    mcCandless["Information Is Beautiful (David McCandless)"]:::express
    lupiDear["Dear Data (Giorgia Lupi, Stefanie Posavec)"]:::express
    tufteV["The Visual Display of Quantitative Information (Edward Tufte)"]:::express
    tufteE["Envisioning Information (Edward Tufte)"]:::express
    tufteB["Beautiful Evidence (Edward Tufte)"]:::express
  end
  subgraph SYSTEM["Systems: Identity at Scale"]
    nycta["NYCTA Graphics Standards Manual (Massimo Vignelli, Bob Noorda)"]:::system
    nasa["NASA Graphics Standards Manual (Richard Danne, Bruce Blackburn)"]:::system
    vignelliCanon["The Vignelli Canon (Massimo Vignelli)"]:::system
    wheeler["Designing Brand Identity (Alina Wheeler)"]:::system
    neumeier["The Brand Gap (Marty Neumeier)"]:::system
    evamy["Logo (Michael Evamy)"]:::system
    mollerup["Marks of Excellence (Per Mollerup)"]:::system
    logoMod["Logo Modernism (Jens Müller)"]:::system
    pent1000["1,000 Marks (Pentagram)"]:::system
    kholmatova["Design Systems (Alla Kholmatova)"]:::system
    alexNotes["Notes on the Synthesis of Form (Christopher Alexander)"]:::system
    alexPattern["A Pattern Language (Christopher Alexander et al.)"]:::system
  end
  subgraph CANON["Canon and Critique"]
    meggs["Meggs' History of Graphic Design (Philip Meggs, Alston Purvis)"]:::canon
    hollisC["Graphic Design: A Concise History (Richard Hollis)"]:::canon
    hollisSwiss["Swiss Graphic Design (Richard Hollis)"]:::canon
    muller["The History of Graphic Design (Jens Müller)"]:::canon
    heller100["100 Ideas That Changed Graphic Design (Steven Heller, Véronique Vienne)"]:::canon
    phaidon["Graphic Classics (Phaidon)"]:::canon
    godfrey["Bibliographic: 100 Classic Graphic Design Books (Jason Godfrey)"]:::canon
    blackAnth["Anthology of Blackness: The State of Black Design (Terresa Moses, Omari Souza, Elizabeth “Dori” Tunstall)"]:::canon
    armstrong["Graphic Design Theory: Readings from the Field (Helen Armstrong)"]:::canon
    lookC["Looking Closer (Bierut, Drenttel, Heller, Holland)"]:::canon
    lupMiller["Design Writing Research (Ellen Lupton, J. Abbott Miller)"]:::canon
    pater["Caps Lock (Ruben Pater)"]:::canon
  end
  subgraph CAT["Semantic Anchors Catalog (existing, reused)"]
    c_tufte["Tufte Style"]:::catalog
    c_dd["Double Diamond"]:::catalog
    c_prog["Progressive Disclosure"]:::catalog
    c_morph["Morphological Box"]:::catalog
    c_chest["Chesterton's Fence"]:::catalog
    c_dreyfus["Dreyfus Model of Skill Acquisition"]:::catalog
    c_bloom["Bloom's Taxonomy"]:::catalog
    c_kano["Kano Model"]:::catalog
    c_premortem["Premortem"]:::catalog
    c_devil["Devil's Advocate"]:::catalog
    c_spike["Spike Solution"]:::catalog
    c_pugh["Pugh-Matrix"]:::catalog
    c_first["First Principles Thinking"]:::catalog
    c_occam["Occam's Razor"]:::catalog
    c_kiss["KISS Principle"]:::catalog
    c_socr["Socratic Method"]:::catalog
    c_cynefin["Cynefin Framework"]:::catalog
    c_genchi["Genchi Genbutsu"]:::catalog
    c_kisho["Kishōtenketsu"]:::catalog
    c_three["Three-Act Structure"]:::catalog
    c_hero["Hero's Journey"]:::catalog
    c_freytag["Freytag's Pyramid"]:::catalog
    c_fichtean["Fichtean Curve"]:::catalog
    c_story["Story Circle (Dan Harmon)"]:::catalog
    c_aida["AIDA Model"]:::catalog
    c_jtbd["Jobs To Be Done (JTBD)"]:::catalog
    c_pyr["Pyramid Principle according to Barbara Minto"]:::catalog
    c_inv["Inverted Pyramid Style"]:::catalog
    c_curse["Curse of Knowledge"]:::catalog
    c_ssot["SSOT (Single Source of Truth)"]:::catalog
    c_adr["ADR according to Nygard"]:::catalog
    c_madr["MADR"]:::catalog
    c_five["Five Whys (Ohno)"]:::catalog
    c_dbs["Decisional Balance Sheet"]:::catalog
    c_a3["A3 Problem Solving"]:::catalog
    c_diat["Diátaxis Framework"]:::catalog
    c_feynman["Feynman Technique"]:::catalog
    c_naur["Programming as Theory Building (Naur)"]:::catalog
    c_second["Second-Order Thinking"]:::catalog
    c_ladder["Laddering (Interview Technique)"]:::catalog
    c_cot["Chain of Thought (CoT)"]:::catalog
    c_dod["Definition of Done"]:::catalog
    c_keep["Keep a Changelog"]:::catalog
    c_bluf["BLUF (Bottom Line Up Front)"]:::catalog
    c_postel["Postel's Law"]:::catalog
    c_zpd["Zone of Proximal Development"]:::catalog
    c_four["Four-Sides Model (Schulz von Thun)"]:::catalog
    c_sender["Sender-Receiver Discrepancy"]:::catalog
    c_qas["Quality Attribute Scenario"]:::catalog
    c_iso["ISO/IEC 25010"]:::catalog
    c_plain["Plain English according to Strunk and White"]:::catalog
    c_poka["Poka-Yoke"]:::catalog
    c_fagan["Fagan Inspection"]:::catalog
    c_andon["Andon"]:::catalog
    c_jidoka["Jidoka"]:::catalog
    c_pdca["PDCA"]:::catalog
    c_kaizen["Kaizen"]:::catalog
    c_strangler["Strangler Fig"]:::catalog
    c_refactor["Refactoring Catalog according to Fowler"]:::catalog
    c_mutation["Mutation Testing"]:::catalog
    c_red["Red/Green TDD"]:::catalog
    c_goodhart["Goodhart's Law"]:::catalog
  end
  subgraph REASON["Reason: Rationale for Every Move"]
    schon["The Reflective Practitioner (Donald Schön)"]:::reason
    cross["Designerly Ways of Knowing (Nigel Cross)"]:::reason
    lawson["How Designers Think (Bryan Lawson)"]:::reason
    simon["The Sciences of the Artificial (Herbert Simon)"]:::reason
    rittel["Dilemmas in a General Theory of Planning (Horst Rittel, Melvin Webber)"]:::reason
    ibis["IBIS: Issue-Based Information System (Horst Rittel)"]:::reason
    dorst["Frame Innovation (Kees Dorst)"]:::reason
    aristotle["Rhetoric (Aristotle)"]:::reason
    bonsiepe["Visual/Verbal Rhetoric (Gui Bonsiepe)"]:::reason
    buchanan["Declaration by Design: Rhetoric, Argument, and Demonstration in Design Practice (Richard Buchanan)"]:::reason
    toulmin["The Uses of Argument (Stephen Toulmin)"]:::reason
    baxandall["Patterns of Intention (Michael Baxandall)"]:::reason
    panofsky["Studies in Iconology (Erwin Panofsky)"]:::reason
    sontag["Against Interpretation (Susan Sontag)"]:::reason
    kandCSA["Concerning the Spiritual in Art (Wassily Kandinsky)"]:::reason
    rand3["Design, Form, and Chaos (Paul Rand)"]:::reason
    sullivan["Form Follows Function (Louis Sullivan)"]:::reason
    loos["Ornament and Crime (Adolf Loos)"]:::reason
    irizarry["Discussing Design (Adam Connor, Aaron Irizarry)"]:::reason
    lupStory["Design Is Storytelling (Ellen Lupton)"]:::reason
  end
  subgraph WELCOME["Welcome: Approachability Without Dilution"]
    maya["MAYA: Most Advanced Yet Acceptable (Raymond Loewy)"]:::welcome
    hitmakers["Hit Makers (Derek Thompson)"]:::welcome
    rogers["Diffusion of Innovations (Everett Rogers)"]:::welcome
    kahneman["Thinking, Fast and Slow (Daniel Kahneman)"]:::welcome
    shklovsky["Art as Technique (Viktor Shklovsky)"]:::welcome
    heath["Made to Stick (Chip Heath, Dan Heath)"]:::welcome
    norman["The Design of Everyday Things (Don Norman)"]:::welcome
    normanE["Emotional Design (Don Norman)"]:::welcome
    krug["Don't Make Me Think (Steve Krug)"]:::welcome
    rocket["Rocket Surgery Made Easy (Steve Krug)"]:::welcome
    nielsen["10 Usability Heuristics (Jakob Nielsen)"]:::welcome
    yablonski["Laws of UX (Jon Yablonski)"]:::welcome
    johnson["Designing with the Mind in Mind (Jeff Johnson)"]:::welcome
    walter["Designing for Emotion (Aarron Walter)"]:::welcome
    mace["The Principles of Universal Design (Ronald Mace et al.)"]:::welcome
    holmes["Mismatch: How Inclusion Shapes Design (Kat Holmes)"]:::welcome
    costanza["Design Justice (Sasha Costanza-Chock)"]:::welcome
    curbcut["The Curb-Cut Effect (Angela Glover Blackwell)"]:::welcome
    kalbag["Accessibility for Everyone (Laura Kalbag)"]:::welcome
    horton["A Web for Everyone (Sarah Horton, Whitney Quesenbery)"]:::welcome
    beier["Reading Letters: Designing for Legibility (Sofie Beier)"]:::welcome
    redish["Letting Go of the Words (Janice Redish)"]:::welcome
    metts["Writing Is Designing (Michael J. Metts, Andy Welfle)"]:::welcome
    lynch["The Image of the City (Kevin Lynch)"]:::welcome
    arthur["Wayfinding: People, Signs, and Architecture (Paul Arthur, Romedi Passini)"]:::welcome
    calori["Signage and Wayfinding Design (Chris Calori)"]:::welcome
  end
  subgraph CRITICS["Critics: A Diverse Panel, Divided by Concern and by Aesthetic School"]
    crit_formal_greenberg["Critic: Formalist (Greenberg)"]:::critic
    crit_formal_arnheim["Critic: Formalist (Arnheim)"]:::critic
    crit_sem_barthes["Critic: Semiotic (Barthes)"]:::critic
    crit_sem_eco["Critic: Semiotic (Eco)"]:::critic
    crit_soc_papanek["Critic: Social (Papanek)"]:::critic
    crit_soc_garland["Critic: Social (Garland)"]:::critic
    crit_inc_holmes["Critic: Inclusion (Holmes)"]:::critic
    crit_inc_mace["Critic: Inclusion (Mace)"]:::critic
    crit_use_krug["Critic: Usability (Krug)"]:::critic
    crit_use_nielsen["Critic: Usability (Nielsen)"]:::critic
    crit_rhet_aristotle["Critic: Rhetoric (Aristotle)"]:::critic
    crit_rhet_buchanan["Critic: Rhetoric (Buchanan)"]:::critic
    crit_hist_meggs["Critic: Historian (Meggs)"]:::critic
    crit_hist_hollis["Critic: Historian (Hollis)"]:::critic
    crit_brand_ries["Critic: Brand Strategy (Ries)"]:::critic
    crit_brand_trout["Critic: Brand Strategy (Trout)"]:::critic
    crit_brand_sharp["Critic: Brand Strategy (Sharp)"]:::critic
    crit_craft_sennett["Critic: Craft (Sennett)"]:::critic
    crit_craft_bringhurst["Critic: Craft (Bringhurst)"]:::critic
    crit_eco_mcdonough["Critic: Ecology (McDonough)"]:::critic
    crit_eco_braungart["Critic: Ecology (Braungart)"]:::critic
    crit_plur_escobar["Critic: Cross-Cultural (Escobar)"]:::critic
    crit_plur_tanizaki["Critic: Cross-Cultural (Tanizaki)"]:::critic
    crit_prov_debord["Critic: Provocateur (Debord)"]:::critic
    crit_prov_shklovsky["Critic: Provocateur (Shklovsky)"]:::critic
    crit_evid_tufte["Critic: Evidence (Tufte)"]:::critic
    crit_evid_cairo["Critic: Evidence (Cairo)"]:::critic
    crit_perc_kahneman["Critic: Perception (Kahneman)"]:::critic
    crit_perc_johnson["Critic: Perception (Johnson)"]:::critic
    crit_wit_fletcher["Critic: Wit (Fletcher)"]:::critic
    crit_wit_munari["Critic: Wit (Munari)"]:::critic
    crit_rupt_shklovsky["Critic: Rupture (Shklovsky)"]:::critic
    crit_rupt_marinetti["Critic: Rupture (Marinetti)"]:::critic
    crit_aesth_wilde["Critic: Aestheticist (Wilde)"]:::critic
    crit_aesth_gautier["Critic: Aestheticist (Gautier)"]:::critic
    crit_aesth_pater["Critic: Aestheticist (Pater)"]:::critic
    crit_sublime_burke["Critic: Sublime (Burke)"]:::critic
    crit_sublime_kant["Critic: Sublime (Kant)"]:::critic
    crit_sigform_bell["Critic: Significant Form (Bell)"]:::critic
    crit_sigform_fry["Critic: Significant Form (Fry)"]:::critic
    crit_music_hanslick["Critic: Musical Structure (Hanslick)"]:::critic
    crit_music_pater["Critic: Musical Structure (Pater)"]:::critic
    crit_nonobj_malevich["Critic: Non-Objective (Malevich)"]:::critic
    crit_nonobj_mondrian["Critic: Non-Objective (Mondrian)"]:::critic
    crit_apollo_wolfflin["Critic: Apollonian Order (Wölfflin)"]:::critic
    crit_apollo_gombrich["Critic: Apollonian Order (Gombrich)"]:::critic
    crit_dionys_nietzsche["Critic: Dionysian Excess (Nietzsche)"]:::critic
    crit_dionys_venturi["Critic: Dionysian Excess (Venturi)"]:::critic
    crit_detach_ortega["Critic: Detachment (Ortega y Gasset)"]:::critic
    crit_detach_sontag["Critic: Detachment (Sontag)"]:::critic
    crit_erasure_miller["Critic: Erasure (Cheryl D. Miller)"]:::critic
    crit_erasure_walters["Critic: Erasure (Kelly Walters)"]:::critic
  end
  subgraph LENSES["Lenses: Each Critic's Own Literature"]
    greenberg["Art and Culture (Clement Greenberg)"]:::lens
    eco["A Theory of Semiotics (Umberto Eco)"]:::lens
    papanek["Design for the Real World (Victor Papanek)"]:::lens
    positioning["Positioning: The Battle for Your Mind (Al Ries, Jack Trout)"]:::lens
    sharp["How Brands Grow (Byron Sharp)"]:::lens
    sennett["The Craftsman (Richard Sennett)"]:::lens
    mcdonough["Cradle to Cradle (William McDonough, Michael Braungart)"]:::lens
    escobar["Designs for the Pluriverse (Arturo Escobar)"]:::lens
    tanizaki["In Praise of Shadows (Jun'ichirō Tanizaki)"]:::lens
    debord["The Society of the Spectacle (Guy Debord)"]:::lens
    walters["Black, Brown + Latinx Design Educators (Kelly Walters)"]:::lens
    cairoLie["How Charts Lie (Alberto Cairo)"]:::lens
    millerCD["Black Designers: Missing in Action (Cheryl D. Miller)"]:::lens
  end
  subgraph PANEL["Panel Method: Convening Diverse Judges"]
    surowiecki["The Wisdom of Crowds (James Surowiecki)"]:::panel
    page["The Difference (Scott E. Page)"]:::panel
    debono["Six Thinking Hats (Edward de Bono)"]:::panel
    lerman["Critical Response Process (Liz Lerman, John Borstel)"]:::panel
  end
  subgraph ADAPT["Adaptation: How the Graph Rewrites Itself"]
    popper["Conjectures and Refutations (Karl Popper)"]:::adapt
    kuhn["The Structure of Scientific Revolutions (Thomas Kuhn)"]:::adapt
    argyris["Theory in Practice: Double-Loop Learning (Chris Argyris, Donald Schön)"]:::adapt
    leanries["The Lean Startup (Eric Ries)"]:::adapt
    taleb["Antifragile (Nassim Nicholas Taleb)"]:::adapt
    meadows["Thinking in Systems (Donella Meadows)"]:::adapt
  end
  subgraph AUTONOMY["Autonomy of Art: Judged on Its Own Terms"]
    kant["Critique of Judgment (Immanuel Kant)"]:::autonomy
    burke["A Philosophical Enquiry into the Sublime and Beautiful (Edmund Burke)"]:::autonomy
    gautier["Preface to Mademoiselle de Maupin (Théophile Gautier)"]:::autonomy
    wilde["Preface to The Picture of Dorian Gray (Oscar Wilde)"]:::autonomy
    waltpater["The Renaissance (Walter Pater)"]:::autonomy
    bell["Art (Clive Bell)"]:::autonomy
    fry["Vision and Design (Roger Fry)"]:::autonomy
    hanslick["On the Musically Beautiful (Eduard Hanslick)"]:::autonomy
    wolfflin["Principles of Art History (Heinrich Wölfflin)"]:::autonomy
    ortega["The Dehumanization of Art (José Ortega y Gasset)"]:::autonomy
    malevich["The Non-Objective World (Kazimir Malevich)"]:::autonomy
    mondrian["Plastic Art and Pure Plastic Art (Piet Mondrian)"]:::autonomy
    nietzsche["The Birth of Tragedy (Friedrich Nietzsche)"]:::autonomy
    gombrich["The Sense of Order (E. H. Gombrich)"]:::autonomy
    poetics["Poetics (Aristotle)"]:::autonomy
  end
  %% Process anchors: each names the DADA workflow concept it stands for (the comment before the node).
  subgraph PROCESS["Process: Traversal, Records and the Stop Test"]
    %% Frontier (one hop from visited anchors, both directions)
    hart["A Formal Basis for the Heuristic Determination of Minimum Cost Paths (Peter Hart, Nils Nilsson, Bertram Raphael)"]:::process
    %% Non-linear traversal and associative trails
    bush["As We May Think (Vannevar Bush)"]:::process
    %% REOPENED moves and dependency-directed backtracking
    stallman["Dependency-Directed Backtracking (Richard Stallman, Gerald Sussman)"]:::process
    %% Branch comparison in a Pugh-Matrix; losers SCRAPped
    pughTD["Total Design: Integrated Methods for Successful Product Engineering (Stuart Pugh)"]:::process
    %% Seed: exploit visited anchors, explore the Frontier
    march["Exploration and Exploitation in Organizational Learning (James G. March)"]:::process
    %% Leverage tiebreak when Frontier candidates rank equal
    pareto["Cours d'économie politique (Vilfredo Pareto)"]:::process
    %% Measure the move, assert on the computed value
    kelvin["Electrical Units of Measurement (William Thomson, Lord Kelvin)"]:::process
    %% Inert lever: a measure stops being a measure once it becomes the target
    goodhartM["Problems of Monetary Management: The U.K. Experience (Charles Goodhart)"]:::process
    %% Saturation (S3)
    glaserStrauss["The Discovery of Grounded Theory (Barney G. Glaser, Anselm L. Strauss)"]:::process
    %% Premortem, WHOLE round R0
    klein["Performing a Project Premortem (Gary Klein)"]:::process
    %% Andon: stop making new moves until the objection is resolved
    ohnoTPS["Toyota Production System: Beyond Large-Scale Production (Taiichi Ohno)"]:::process
    %% Looking back before closing (stop test)
    polya["How to Solve It (George Pólya)"]:::process
    %% Compliance Check: every line pointed to where it is satisfied
    gawande["The Checklist Manifesto (Atul Gawande)"]:::process
    %% Carry-Forward Ledger: tacit run knowledge made explicit
    nonaka["The Knowledge-Creating Company (Ikujiro Nonaka, Hirotaka Takeuchi)"]:::process
    polanyi["The Tacit Dimension (Michael Polanyi)"]:::process
    %% Degenerating programme triggers a frame swap
    lakatos["Proofs and Refutations (Imre Lakatos)"]:::process
    %% S4 ambition push: escalate the chosen Breaker, with a measured delta
    locke["A Theory of Goal Setting and Task Performance (Edwin A. Locke, Gary P. Latham)"]:::process
  end
  fft -->|debate context for| lookC
  fft -.->|reaffirmed by| pater
  brody -->|signatory of| fft
  barnbrook -->|signatory of| fft
  glaser -->|signatory of| fft
  mauM -->|process maxims for| c_dd
  oblique -.->|maxim list echoes| mauM
  oblique -->|diverge tool for| c_dd
  oblique -.->|chance procedure echoes| tzara
  young -->|new combination of old elements| c_morph
  sideways -->|lateral practice extends| young
  kleon -.->|popularizes| young
  rubin -->|stance companion to| kleon
  rubin -.->|attention to seeing echoes| berger
  munariF -->|imagination method complements| young
  hara -.->|extends| munariDA
  munariDA -->|method for| munariF
  haraW -->|stance of| hara
  haraW -.->|emptiness counterpoint to| c_tufte
  haraW -->|restraint shared with| c_occam
  sagmB -.->|extends| sagm
  sagmB -.->|beauty as function answers| rams
  c_kano -->|delighters motivate| sagmB
  scher -.->|contrasts with| vignelliCanon
  scher -.->|identity as environment answers| wheeler
  rand1 -->|principles behind| rand2
  rand1 -->|influences| glaser
  rand2 -.->|modernist root of| vignelliCanon
  glaser -.->|expressive counterpoint to| vignelliCanon
  bierut -.->|wit lineage from| sideways
  c_aida -->|attention arc for| bierut
  bantjes -.->|ornament answers| rams
  c_genchi -->|go and see first-hand for| sideways
  c_first -->|essence method for| hara
  gestalt -->|grounds| arnheim
  kandinsky -->|informs| dondis
  dondis -->|systematizes| wong
  arnheim -->|basis of| vh
  dondis -->|emphasis and subordination| vh
  gestalt -->|operationalized as| crap
  crap -->|taught in| ndb
  upd -->|catalogues| gestalt
  vh -.->|content analogue| c_inv
  c_pyr -->|structure analogue| vh
  rams -->|less but better| c_occam
  c_kiss -.->|simplicity echoes| rams
  mies -->|slogan behind| rams
  mb -->|codifies| itstyle
  ruder -->|Basel craft for| itstyle
  gerstner -->|programme method of| itstyle
  gerstner -->|rule-based variation for| kholmatova
  samDE -->|builds on| wong
  elamGeo -->|proportion for| mb
  bring -->|canon for| lupType
  lupType -.->|popularizes| bring
  carterDay -->|form and communication companion to| lupType
  lupType -->|Letter Text Grid leads to| mb
  newtypo -->|radical phase precedes| tschichold
  tschichold -.->|later classicism contradicts| newtypo
  newtypo -->|roots of| itstyle
  albers -.->|experiential counterpoint to| itten
  itten -->|formalizes| itten7
  bauhaus -->|taught| albers
  bauhaus -->|grounds| itten
  bauhaus -->|taught| kandinsky
  bauhaus -->|taught| moholy
  bauhaus -->|precedes| itstyle
  wcag -.->|accessibility floor under| carson
  wcag -.->|contrast floor constrains| albers
  c_dreyfus -->|novice stage follows| crap
  c_dreyfus -->|expert stage breaks| samBreak
  c_chest -->|know why the rule exists| mb
  c_chest -->|know why the rule exists| samBreak
  samBreak -.->|loosens| mb
  weingart -.->|breaks open| itstyle
  ruder -->|teacher lineage for| weingart
  c_chest -.->|gate passed before| weingart
  weingart -->|influences| greiman
  weingart -->|workshop influence on| carson
  greiman -->|digital typography parallels| emigre
  mccoy -->|Cranbrook lineage for| fella
  mccoy -->|parallel discourse to| emigre
  carson -.->|same digital moment as| emigre
  brody -.->|parallel expressive practice to| carson
  blauvelt -->|contemporary survey for| muller
  lissitzky -->|typographic revolution for| newtypo
  marinetti -->|typographic liberation precedes| lissitzky
  marinetti -->|provocation form precedes| tzara
  tzara -->|provocation form for| breton
  breton -.->|juxtaposition echoed in| sideways
  moholy -->|photo-typography for| newtypo
  mcluhan -.->|form as message echoed in| carson
  venturi1 -.->|less is a bore answers| mies
  venturi2 -->|follows| venturi1
  venturi2 -->|vernacular lettering parallels| fella
  saville -.->|borrows from| itstyle
  lubalin -.->|expressive counterpoint to| itstyle
  bass -.->|peer of| rand1
  brodovitch -.->|expressive editorial counterpoint to| itstyle
  boom -.->|book as object answers| tschichold
  c_curse -.->|insider obscurity hazard for| carson
  chromo -->|color courage for| itten7
  mccloud -->|sequence analogue for| c_kisho
  mccloud -->|sequence theory for| c_three
  c_three -.->|simplifies| c_freytag
  c_fichtean -->|crisis-driven variant of| c_freytag
  c_hero -->|variant of| c_story
  c_hero -->|transformation arc for| wheeler
  c_story -->|loop for| c_three
  barthesM -->|signs theory for| mollerup
  barthesM -->|myth of brand for| wheeler
  barthesI -->|image-text relation for| lupMiller
  berger -->|visual literacy critique for| dondis
  bang -->|visual semantics for| arnheim
  mcCandless -.->|ambitious counterpoint to| c_tufte
  lupiDear -.->|hand-drawn data art answers| tufteV
  tufteV -->|names| c_tufte
  tufteE -->|extends| tufteV
  tufteB -->|extends| tufteE
  tufteE -->|layering and separation| c_prog
  vignelliCanon -->|systems in| nycta
  nasa -.->|parallel modernist system to| nycta
  nasa -->|template for| wheeler
  itstyle -->|aesthetic of| nycta
  neumeier -->|differentiation for| wheeler
  logoMod -->|modernist marks precede| evamy
  mollerup -->|mark theory for| evamy
  pent1000 -->|case library for| wheeler
  wheeler -->|strategy uses| c_jtbd
  kholmatova -->|design language for| c_ssot
  alexNotes -->|precedes| alexPattern
  alexPattern -->|patterns for| kholmatova
  alexNotes -.->|analytic counterpoint to| oblique
  c_dd -->|explore options with| c_morph
  c_morph -->|select boldest with| c_pugh
  c_pugh -->|test with| c_spike
  c_spike -->|stress with| c_premortem
  c_premortem -.->|iterate back to| c_dd
  c_devil -.->|challenges cliche in| c_pugh
  c_socr -->|critique questions for| c_premortem
  c_cynefin -->|probe sense respond for| c_spike
  c_bloom -->|create tier for| young
  c_jtbd -->|framing for| c_dd
  meggs -.->|contrasted with| hollisC
  hollisC -.->|contrasted with| meggs
  hollisSwiss -->|history of| itstyle
  muller -->|compact sweep of| meggs
  heller100 -->|ideas for| muller
  phaidon -->|500 works for| heller100
  godfrey -->|meta-canon of| meggs
  godfrey -->|includes| mb
  armstrong -->|theory readings for| lookC
  lookC -->|essays for| lupMiller
  pater -.->|questions branding in| wheeler
  schon -->|reflection-in-action for| c_spike
  schon -.->|reflection-on-action feeds| c_adr
  oblique -.->|chance move justified afterwards by| schon
  c_dreyfus -.->|expert intuition needs articulation by| schon
  cross -.->|designerly knowing grounds| schon
  lawson -->|studies of designers for| cross
  simon -.->|contrasted with| rittel
  rittel -->|wicked problem frame for| dorst
  rittel -->|invented| ibis
  ibis -->|issue position argument precedes| c_adr
  dorst -->|frame creation for| c_dd
  dorst -->|frame supplies context for| c_adr
  aristotle -->|ethos pathos logos for| buchanan
  bonsiepe -->|visual rhetoric precedes| buchanan
  toulmin -->|argument model for| buchanan
  buchanan -->|design as argument for| bierut
  toulmin -->|claim grounds warrant beneath| c_pyr
  c_bluf -->|lead with the decision for| c_adr
  c_devil -.->|rebuttal for| toulmin
  c_socr -->|questions the warrant of| toulmin
  c_five -->|root intent for| baxandall
  c_ladder -->|attribute to value ladder for| c_five
  barthesI -.->|death of the author counters| baxandall
  panofsky -->|iconological reading precedes| barthesM
  sontag -.->|against over-explanation tempers| buchanan
  sontag -.->|resonates with emptiness of| haraW
  kandCSA -->|inner necessity grounds| kandinsky
  kandCSA -->|inner necessity justifies| samBreak
  rand3 -->|extends| rand2
  rand3 -->|formal rationale for| c_adr
  sullivan -->|functional rationale precedes| rams
  venturi2 -.->|decorated shed answers| sullivan
  loos -->|anti-ornament precedes| mies
  bantjes -.->|ornament defends against| loos
  irizarry -->|critique tests| c_adr
  lupStory -->|narrative form for| c_diat
  c_diat -->|explanation quadrant houses| c_adr
  c_madr -->|markdown template of| c_adr
  c_second -->|consequences section for| c_adr
  c_dbs -->|weigh alternatives for| c_adr
  c_pugh -->|alternatives matrix for| c_adr
  c_a3 -->|one-page rationale format for| c_adr
  c_feynman -->|plain-language test for| c_adr
  c_feynman -.->|antidote to| c_curse
  c_naur -->|maker's theory must be recorded in| c_adr
  c_naur -.->|parallels| baxandall
  c_dod -->|move is done when rationale exists in| c_adr
  c_keep -->|changelog of moves for| c_adr
  c_cot -->|stepwise reasoning shown in| c_adr
  c_premortem -->|anticipated failure recorded in| c_adr
  c_chest -->|document why the fence exists in| c_adr
  c_adr -->|type decision recorded for| bring
  c_adr -->|grid decision recorded for| mb
  c_adr -->|color decision recorded for| albers
  c_adr -->|rupture recorded for| samBreak
  c_adr -->|identity decision recorded for| wheeler
  c_adr -->|sequence decision recorded for| mccloud
  c_adr -->|data decision recorded for| tufteV
  c_adr -->|image decision recorded for| barthesM
  c_adr -->|scale decision recorded for| vh
  hitmakers -->|popularizes| maya
  rogers -->|compatibility and trialability for| maya
  heath -->|stickiness recipe for| maya
  heath -->|popularizes| c_curse
  kahneman -->|cognitive ease grounds| krug
  shklovsky -.->|making strange counters cognitive ease of| kahneman
  shklovsky -->|making strange for| samBreak
  shklovsky -->|making strange for| sideways
  maya -.->|tempers strangeness of| shklovsky
  maya -->|bounds the break of| samBreak
  maya -.->|acceptability limit on| carson
  maya -->|dual criterion for| c_adr
  c_kano -->|basics are access while delighters are ambition for| maya
  c_zpd -->|challenge just beyond reach tunes| maya
  c_prog -->|approachable surface and ambitious depth for| maya
  c_pugh -->|score every concept on both poles for| maya
  c_dbs -->|weigh both poles for| maya
  c_premortem -->|imagine nobody dares approach for| maya
  c_jtbd -->|audience job frames welcome for| maya
  c_four -->|relationship side sets tone for| maya
  normanE -->|visceral behavioral reflective levels for| maya
  normanE -->|visceral appeal for| sagmB
  normanE -->|extends| norman
  norman -->|signifiers and affordances for| krug
  walter -->|pleasure atop usability for| krug
  krug -->|usability for| nielsen
  rocket -->|cheap testing with real people for| krug
  rocket -->|watch real people for| c_genchi
  c_sender -->|intent versus reception for| baxandall
  c_sender -.->|gap between intent and reception tested by| rocket
  c_sender -->|intent versus reading for| barthesI
  nielsen -->|heuristics for| yablonski
  nielsen -->|error prevention| c_poka
  c_postel -->|tolerance for audience variation for| nielsen
  yablonski -->|Jakob's Law familiarity for| maya
  yablonski -->|psychology from| upd
  upd -->|aesthetic-usability effect for| maya
  johnson -->|perception limits for| gestalt
  johnson -->|memory limits for| krug
  mace -->|universal floor for| wcag
  mace -->|inclusive principles for| holmes
  holmes -->|exclusion mismatch recorded in| c_adr
  costanza -->|equity critique extends| holmes
  costanza -.->|equity critique reinforces| pater
  curbcut -->|access as ambition multiplier for| maya
  curbcut -.->|accessibility benefits everyone, see| mace
  kalbag -->|practice for| wcag
  horton -->|practice for| wcag
  beier -->|legibility research for| bring
  beier -->|legibility research for| lupType
  beier -.->|legibility evidence constrains| weingart
  c_plain -->|concision for| redish
  redish -->|plain-language practice for| metts
  metts -->|words as interface for| krug
  lynch -->|legibility and imageability for| nycta
  arthur -->|wayfinding for| nycta
  calori -->|signage practice for| arthur
  lynch -->|city legibility for| arthur
  c_qas -->|testable approachability scenario for| c_adr
  c_iso -->|usability and accessibility characteristics for| c_qas
  wcag -->|measurable access for| c_qas
  bierut -->|wit as welcome for| maya
  sideways -->|humor as welcome for| maya
  haraW -->|emptiness as invitation for| maya
  crit_formal_arnheim -->|judges perceptual form with| arnheim
  crit_formal_greenberg -->|judges color with| albers
  crit_formal_arnheim -->|judges color with| albers
  crit_formal_greenberg -->|judges structure with| mb
  crit_formal_arnheim -->|judges structure with| mb
  crit_formal_greenberg -->|formalist canon from| greenberg
  crit_sem_barthes -->|reads signs with| barthesM
  crit_sem_eco -->|reads sign systems with| eco
  crit_sem_barthes -->|reads layers of meaning with| panofsky
  crit_sem_eco -->|reads layers of meaning with| panofsky
  crit_soc_papanek -->|asks who benefits with| papanek
  crit_soc_garland -->|asks about purpose with| fft
  crit_soc_papanek -->|asks about commerce with| pater
  crit_soc_garland -->|asks about commerce with| pater
  crit_inc_holmes -->|finds who is excluded with| holmes
  crit_inc_mace -->|checks access with| mace
  crit_inc_holmes -->|measures access with| wcag
  crit_inc_mace -->|measures access with| wcag
  crit_use_krug -->|tests first-use with| krug
  crit_use_nielsen -->|audits with| nielsen
  crit_use_krug -->|checks signifiers with| norman
  crit_use_nielsen -->|checks signifiers with| norman
  crit_rhet_aristotle -->|audits appeals with| aristotle
  crit_rhet_buchanan -->|audits design as argument with| buchanan
  crit_rhet_aristotle -->|audits claims with| toulmin
  crit_rhet_buchanan -->|audits claims with| toulmin
  crit_hist_meggs -->|checks precedent with| meggs
  crit_hist_hollis -->|checks lineage with| hollisC
  crit_hist_meggs -->|checks ideas with| heller100
  crit_hist_hollis -->|checks ideas with| heller100
  crit_hist_meggs -->|checks precedent with| blackAnth
  crit_hist_hollis -->|checks precedent with| blackAnth
  crit_brand_ries -->|checks distinctiveness with| positioning
  crit_brand_trout -->|checks distinctiveness with| positioning
  crit_brand_sharp -->|checks reach and memory with| sharp
  crit_brand_ries -->|checks identity with| wheeler
  crit_brand_trout -->|checks identity with| wheeler
  crit_brand_sharp -->|checks identity with| wheeler
  crit_craft_sennett -->|checks making with| sennett
  crit_craft_bringhurst -->|checks type with| bring
  crit_craft_sennett -->|checks the page with| tschichold
  crit_craft_bringhurst -->|checks the page with| tschichold
  crit_eco_mcdonough -->|checks material cost with| mcdonough
  crit_eco_braungart -->|checks material cost with| mcdonough
  crit_eco_mcdonough -->|checks consequence with| papanek
  crit_eco_braungart -->|checks consequence with| papanek
  crit_plur_escobar -->|questions universal claims with| escobar
  crit_plur_tanizaki -->|questions cultural default with| tanizaki
  crit_plur_escobar -->|questions the Western canon with| walters
  crit_plur_tanizaki -->|questions the Western canon with| walters
  crit_plur_escobar -->|checks restraint with| hara
  crit_plur_tanizaki -->|checks restraint with| hara
  crit_erasure_miller -->|asks who the record omits with| millerCD
  crit_erasure_walters -->|asks what the canon leaves out with| walters
  crit_erasure_walters -->|enters the work the canon owes with| blackAnth
  crit_erasure_miller -.->|charges the roster of| crit_plur_escobar
  crit_erasure_miller -.->|charges the roster of| crit_plur_tanizaki
  millerCD -.->|charges the omission of| meggs
  crit_prov_debord -->|attacks the spectacle with| debord
  crit_prov_shklovsky -->|makes strange with| shklovsky
  crit_prov_debord -->|answers orthodoxy with| venturi2
  crit_prov_shklovsky -->|answers orthodoxy with| venturi2
  crit_evid_tufte -->|checks graphical integrity with| tufteV
  crit_evid_cairo -->|checks honesty with| cairoLie
  crit_evid_tufte -->|checks density with| c_tufte
  crit_evid_cairo -->|checks density with| c_tufte
  crit_perc_kahneman -->|checks cognitive ease with| kahneman
  crit_perc_johnson -->|checks perception limits with| johnson
  crit_perc_kahneman -->|checks grouping with| gestalt
  crit_perc_johnson -->|checks grouping with| gestalt
  crit_wit_fletcher -->|checks play with| sideways
  crit_wit_munari -->|checks imagination with| munariF
  crit_wit_fletcher -->|checks persuasion with| bierut
  crit_wit_munari -->|checks persuasion with| bierut
  crit_formal_greenberg -.->|accused of ignoring context by| crit_soc_papanek
  crit_formal_greenberg -.->|accused of ignoring context by| crit_soc_garland
  crit_formal_arnheim -.->|accused of ignoring context by| crit_soc_papanek
  crit_formal_arnheim -.->|accused of ignoring context by| crit_soc_garland
  crit_prov_debord -.->|attacks smoothness favored by| crit_use_krug
  crit_prov_debord -.->|attacks smoothness favored by| crit_use_nielsen
  crit_prov_shklovsky -.->|attacks smoothness favored by| crit_use_krug
  crit_prov_shklovsky -.->|attacks smoothness favored by| crit_use_nielsen
  crit_use_krug -.->|demands clarity from| crit_prov_debord
  crit_use_krug -.->|demands clarity from| crit_prov_shklovsky
  crit_use_nielsen -.->|demands clarity from| crit_prov_debord
  crit_use_nielsen -.->|demands clarity from| crit_prov_shklovsky
  crit_brand_ries -.->|pulls toward recognisability against| crit_prov_debord
  crit_brand_ries -.->|pulls toward recognisability against| crit_prov_shklovsky
  crit_brand_trout -.->|pulls toward recognisability against| crit_prov_debord
  crit_brand_trout -.->|pulls toward recognisability against| crit_prov_shklovsky
  crit_brand_sharp -.->|pulls toward recognisability against| crit_prov_debord
  crit_brand_sharp -.->|pulls toward recognisability against| crit_prov_shklovsky
  crit_eco_mcdonough -.->|questions material cost of| crit_craft_sennett
  crit_eco_mcdonough -.->|questions material cost of| crit_craft_bringhurst
  crit_eco_braungart -.->|questions material cost of| crit_craft_sennett
  crit_eco_braungart -.->|questions material cost of| crit_craft_bringhurst
  crit_plur_escobar -.->|questions universalism of| crit_inc_holmes
  crit_plur_escobar -.->|questions universalism of| crit_inc_mace
  crit_plur_tanizaki -.->|questions universalism of| crit_inc_holmes
  crit_plur_tanizaki -.->|questions universalism of| crit_inc_mace
  crit_sem_barthes -.->|reads past the argument of| crit_rhet_aristotle
  crit_sem_barthes -.->|reads past the argument of| crit_rhet_buchanan
  crit_sem_eco -.->|reads past the argument of| crit_rhet_aristotle
  crit_sem_eco -.->|reads past the argument of| crit_rhet_buchanan
  crit_evid_tufte -.->|demands honesty from| crit_wit_fletcher
  crit_evid_tufte -.->|demands honesty from| crit_wit_munari
  crit_evid_cairo -.->|demands honesty from| crit_wit_fletcher
  crit_evid_cairo -.->|demands honesty from| crit_wit_munari
  crit_hist_meggs -.->|reminds of precedent for| crit_prov_debord
  crit_hist_meggs -.->|reminds of precedent for| crit_prov_shklovsky
  crit_hist_hollis -.->|reminds of precedent for| crit_prov_debord
  crit_hist_hollis -.->|reminds of precedent for| crit_prov_shklovsky
  crit_perc_kahneman -.->|tests the claims of| crit_formal_greenberg
  crit_perc_kahneman -.->|tests the claims of| crit_formal_arnheim
  crit_perc_johnson -.->|tests the claims of| crit_formal_greenberg
  crit_perc_johnson -.->|tests the claims of| crit_formal_arnheim
  page -->|choose critics for maximum cognitive difference| CRITICS
  surowiecki -->|keep judgments independent| CRITICS
  debono -->|parallel viewpoints for| CRITICS
  lerman -->|four-step feedback for| CRITICS
  c_fagan -->|assign inspection roles to| CRITICS
  c_devil -->|assign formal dissent to| CRITICS
  c_premortem -->|pre-load objections for| CRITICS
  c_socr -->|question instead of assert, for| CRITICS
  irizarry -->|critique etiquette for| CRITICS
  CRITICS -->|may pull| c_andon
  c_andon -->|signals| c_jidoka
  c_jidoka -->|stop and fix at the source in| c_adr
  CRITICS -->|object to each move recorded in| c_adr
  CRITICS -->|score both poles of| maya
  popper -->|treat every anchor choice as a conjecture and try to refute it, for| CRITICS
  popper -->|mark scrapped moves as superseded in| c_adr
  c_chest -.->|ask why the anchor was there before scrapping| popper
  c_refactor -->|adapt a move without changing its intent in| c_adr
  c_strangler -->|replace a failing anchor gradually with a sibling in| c_adr
  c_strangler -->|sibling is reached by an existing edge, even a dotted one, from| maya
  CRITICS -.->|anomalies accumulate into| kuhn
  kuhn -->|swap the frame when anomalies cluster, for| dorst
  argyris -->|double loop revises the governing criterion in| maya
  argyris -->|double loop revises the panel itself in| CRITICS
  schon -->|co-author of double loop| argyris
  meadows -->|leverage points: change goals before parameters, for| argyris
  leanries -->|pivot or persevere after each round, for| c_pdca
  c_pdca -->|check step is the critic round of| CRITICS
  c_pdca -.->|act step restarts| c_dd
  c_kaizen -->|small continuous improvements for| c_pdca
  taleb -.->|gain from disorder, so invite critique, for| CRITICS
  c_goodhart -.->|do not optimize the critic score of| CRITICS
  c_mutation -->|remove an anchor and see whether any critic notices, to test| CRITICS
  c_red -->|criteria that fail first define done for| c_dod
  c_dod -->|done when objections are resolved or recorded in| c_keep
  c_spike -->|cheapest test of an adapted move for| c_pdca
  crit_sem_barthes -->|reads image and text with| barthesI
  crit_wit_fletcher -->|checks wit with| bierut
  crit_wit_munari -->|checks wit with| bierut
  crit_rupt_shklovsky -->|makes strange with| shklovsky
  crit_rupt_marinetti -->|breaks form with| marinetti
  crit_rupt_shklovsky -->|breaks the grid with| samBreak
  crit_rupt_marinetti -->|breaks the grid with| samBreak
  crit_aesth_gautier -->|defends art for its own sake with| gautier
  crit_aesth_wilde -->|defends uselessness with| wilde
  crit_aesth_pater -->|defends sensation with| waltpater
  crit_sublime_burke -->|seeks awe with| burke
  crit_sublime_kant -->|tests judgment with| kant
  crit_sigform_bell -->|tests significant form with| bell
  crit_sigform_fry -->|tests design and vision with| fry
  crit_sigform_bell -->|tests inner necessity with| kandCSA
  crit_sigform_fry -->|tests inner necessity with| kandCSA
  crit_music_hanslick -->|tests form as content with| hanslick
  crit_music_pater -->|tests aspiration to music with| waltpater
  crit_music_hanslick -->|tests rhythm with| kandinsky
  crit_music_pater -->|tests rhythm with| kandinsky
  crit_nonobj_malevich -->|tests pure feeling with| malevich
  crit_nonobj_mondrian -->|tests pure plastic means with| mondrian
  crit_nonobj_malevich -->|tests abstraction with| kandinsky
  crit_nonobj_mondrian -->|tests abstraction with| kandinsky
  crit_apollo_wolfflin -->|tests order and unity with| wolfflin
  crit_apollo_gombrich -->|tests ordered decoration with| gombrich
  crit_apollo_wolfflin -->|tests unity with| poetics
  crit_apollo_gombrich -->|tests unity with| poetics
  crit_dionys_nietzsche -->|tests intoxication with| nietzsche
  crit_dionys_nietzsche -->|tests ornament with| bantjes
  crit_dionys_venturi -->|tests ornament with| bantjes
  crit_dionys_venturi -->|tests complexity with| venturi1
  crit_detach_sontag -->|guards against over-interpretation with| sontag
  crit_detach_ortega -->|guards the dehumanized work with| ortega
  crit_detach_ortega -->|guards emptiness with| haraW
  crit_detach_sontag -->|guards emptiness with| haraW
  crit_apollo_wolfflin -.->|order challenged by| crit_dionys_nietzsche
  crit_apollo_wolfflin -.->|order challenged by| crit_dionys_venturi
  crit_apollo_gombrich -.->|order challenged by| crit_dionys_nietzsche
  crit_apollo_gombrich -.->|order challenged by| crit_dionys_venturi
  crit_dionys_nietzsche -.->|excess disciplined by| crit_apollo_wolfflin
  crit_dionys_nietzsche -.->|excess disciplined by| crit_apollo_gombrich
  crit_dionys_venturi -.->|excess disciplined by| crit_apollo_wolfflin
  crit_dionys_venturi -.->|excess disciplined by| crit_apollo_gombrich
  crit_nonobj_malevich -.->|refuses the signs read by| crit_sem_barthes
  crit_nonobj_malevich -.->|refuses the signs read by| crit_sem_eco
  crit_nonobj_mondrian -.->|refuses the signs read by| crit_sem_barthes
  crit_nonobj_mondrian -.->|refuses the signs read by| crit_sem_eco
  crit_sublime_burke -.->|overwhelm answered by ease of| crit_perc_kahneman
  crit_sublime_burke -.->|overwhelm answered by ease of| crit_perc_johnson
  crit_sublime_kant -.->|overwhelm answered by ease of| crit_perc_kahneman
  crit_sublime_kant -.->|overwhelm answered by ease of| crit_perc_johnson
  crit_rupt_shklovsky -.->|rupture checked against precedent by| crit_hist_meggs
  crit_rupt_shklovsky -.->|rupture checked against precedent by| crit_hist_hollis
  crit_rupt_marinetti -.->|rupture checked against precedent by| crit_hist_meggs
  crit_rupt_marinetti -.->|rupture checked against precedent by| crit_hist_hollis
  crit_wit_fletcher -.->|levity tempers awe of| crit_sublime_burke
  crit_wit_fletcher -.->|levity tempers awe of| crit_sublime_kant
  crit_wit_munari -.->|levity tempers awe of| crit_sublime_burke
  crit_wit_munari -.->|levity tempers awe of| crit_sublime_kant
  crit_detach_ortega -.->|warns against over-explaining by| crit_formal_greenberg
  crit_detach_ortega -.->|warns against over-explaining by| crit_formal_arnheim
  crit_detach_sontag -.->|warns against over-explaining by| crit_formal_greenberg
  crit_detach_sontag -.->|warns against over-explaining by| crit_formal_arnheim
  crit_aesth_wilde -.->|sensation answers the structure of| crit_sigform_bell
  crit_aesth_wilde -.->|sensation answers the structure of| crit_sigform_fry
  crit_aesth_gautier -.->|sensation answers the structure of| crit_sigform_bell
  crit_aesth_gautier -.->|sensation answers the structure of| crit_sigform_fry
  crit_aesth_pater -.->|sensation answers the structure of| crit_sigform_bell
  crit_aesth_pater -.->|sensation answers the structure of| crit_sigform_fry
  crit_music_hanslick -.->|time and rhythm answer the stillness of| crit_nonobj_malevich
  crit_music_hanslick -.->|time and rhythm answer the stillness of| crit_nonobj_mondrian
  crit_music_pater -.->|time and rhythm answer the stillness of| crit_nonobj_malevich
  crit_music_pater -.->|time and rhythm answer the stillness of| crit_nonobj_mondrian
  burke -->|sublime precedes| kant
  kant -->|disinterested judgment grounds| bell
  gautier -->|art for art's sake precedes| wilde
  waltpater -->|aestheticism precedes| wilde
  wilde -.->|all art is useless answers| sullivan
  bell -->|formalist lineage to| greenberg
  fry -->|Bloomsbury formalism with| bell
  hanslick -->|form as content parallels| bell
  waltpater -.->|all art aspires to music, echoes| hanslick
  wolfflin -->|formal analysis precedes| arnheim
  gombrich -->|psychology of decoration for| bantjes
  sontag -.->|against interpretation echoes| ortega
  kandCSA -->|non-objective lineage for| malevich
  mondrian -.->|rival purity to| malevich
  malevich -->|supremacy of form for| lissitzky
  mondrian -->|orthogonal order precedes| itstyle
  bell -->|significant form complements| kandCSA
  rubin -->|make for the work first, for| kandCSA
  poetics -->|unity of action precedes| c_three
  nietzsche -->|Apollonian and Dionysian for| gombrich
  tanizaki -->|aesthetic of shadow for| haraW
  panofsky -->|iconological reading precedes| barthesI
  c_adr -->|image decision recorded for| barthesI
  armstrong -->|theory readings for| lupMiller
  crit_dionys_nietzsche -->|tests typographic excess with| barnbrook
  crit_dionys_venturi -->|tests typographic excess with| barnbrook
  barnbrook -.->|same expressive moment as| brody
  kandCSA -->|Autonomous mode: inner necessity is the governing criterion of| c_adr
  CRITICS -->|Autonomous mode: judge each move against| kandCSA
  argyris -->|double loop revises the Autonomous criterion in| kandCSA
  %% Process edges. Dotted edges are back-references: they point to an anchor already visited.
  bush -->|associative trails precede the Frontier| hart
  bush -.->|trail back-references reopen| stallman
  hart -->|one-hop frontier of unvisited neighbours| march
  hart -->|R0 objections become the first Frontier candidates| klein
  march -->|exploit visited anchors, explore the Frontier for the seed| CRITICS
  stallman -->|reopens every dependent move of| c_adr
  stallman -.->|dependency back-reference to the seed| hart
  pughTD -->|selection matrix compares spike branches in| c_pugh
  pughTD -->|scraps the losing branch| c_spike
  pareto -->|leverage tiebreak ranks equal candidates by| meadows
  kelvin -->|measure the move before judging it| c_genchi
  kelvin -.->|assert on the computed value| popper
  goodhartM -->|inert lever: a measured target stops measuring| c_goodhart
  goodhartM -->|S4 demands a measured delta, not a declared push| locke
  glaserStrauss -->|S3 saturation across two WHOLE rounds| CRITICS
  klein -->|premortem R0 on an inherited artifact| c_premortem
  ohnoTPS -->|andon: stop new moves until resolved| c_andon
  ohnoTPS -->|Five Whys resolve the objection| c_five
  polya -->|looking back precedes the stop test S1 to S5| c_dod
  gawande -->|compliance check, one line per requirement| c_dod
  nonaka -->|tacit run knowledge made explicit as the Carry-Forward Ledger| c_naur
  polanyi -->|we know more than we can tell, so the ledger records facts| nonaka
  lakatos -->|degenerating programme triggers a frame swap| kuhn
  lakatos -.->|a refuted premise is an OVERRULE, not a move| popper
  locke -->|S4 ambition push escalates the chosen Breaker in| BREAK
  rams -->|deletion review: less, but better| c_refactor
  toulmin -->|grounds, warrant and rebuttal for each objection| c_adr
  popper -->|a change that no measurement can refute is not a change| kelvin
  classDef process fill:#f1f5f9,stroke:#334155,color:#111827
  classDef stance fill:#fef3c7,stroke:#b45309,color:#111827
  classDef rules fill:#e5e7eb,stroke:#374151,color:#111827
  classDef break fill:#fce7f3,stroke:#be185d,color:#111827
  classDef express fill:#ede9fe,stroke:#6d28d9,color:#111827
  classDef system fill:#dcfce7,stroke:#15803d,color:#111827
  classDef canon fill:#e2e8f0,stroke:#475569,color:#111827
  classDef catalog fill:#dbeafe,stroke:#1d4ed8,color:#111827
  classDef reason fill:#ccfbf1,stroke:#0f766e,color:#111827
  classDef welcome fill:#ffedd5,stroke:#c2410c,color:#111827
  classDef critic fill:#fee2e2,stroke:#b91c1c,color:#111827
  classDef lens fill:#fae8ff,stroke:#a21caf,color:#111827
  classDef panel fill:#cffafe,stroke:#0e7490,color:#111827
  classDef adapt fill:#ecfccb,stroke:#4d7c0f,color:#111827
  classDef autonomy fill:#fef9c3,stroke:#a16207,color:#111827
  classDef kept fill:#bbf7d0,stroke:#15803d,color:#111827
  classDef adapted fill:#fde68a,stroke:#b45309,color:#111827
  classDef scrapped fill:#fecaca,stroke:#b91c1c,stroke-dasharray:4,color:#111827
  classDef visited fill:#ffffff,stroke:#111827,stroke-width:3px,color:#111827
```
