/* =========================================================
   JOURNAL ENTRIES - add new lines here
   datum : "DD.MM.YYYY"               (required)
   bis   : "DD.MM.YYYY"               (optional, multi-day)
   typ   : "live" or "studio"         (live = Live rubric + home page; anything else = Studio rubric)
   titel : "What"                     (required)
   ort   : "Place"                    (optional)
   link  : "https://..."              (optional, e.g. tickets)
   This one list feeds the home page (next show + upcoming dates) and the journal page.
   Order does not matter - everything is sorted automatically.
   ========================================================= */
window.JOURNAL = [
  { datum: "17.06.2028", typ: "live", titel: "Michael Patrick Kelly \u00b7 Anniversary Show", ort: "Waldb\u00fchne, Berlin (DE)", link: "https://www.michael-patrick-kelly.com/#s-tour" },
  { datum: "03.04.2027", typ: "live", titel: "Andr\u00e9 Heller", ort: "Wiener Konzerthaus, Vienna (AT)", link: "https://konzerthaus.at/en/program-and-tickets/andre-heller-live/64518" },
  { datum: "01.02.2027", bis: "04.02.2027", typ: "studio", titel: "Production, Johannes Hartl" },
  { datum: "29.01.2027", bis: "31.01.2027", typ: "studio", titel: "Studio recording, Johannes Hartl" },
  { datum: "11.01.2027", typ: "studio", titel: "Studio production, J. Rodrigues" },
  { datum: "07.01.2027", typ: "projekt", titel: "LETTERS" },
  { datum: "17.12.2026", bis: "15.02.2027", typ: "studio", titel: "Album production, Timo Langner" },
  { datum: "24.06.2027", typ: "live", titel: "Michael Patrick Kelly", ort: "Domplatz, Fulda (DE)", link: "https://www.michael-patrick-kelly.com/#s-tour" },
  { datum: "25.06.2027", typ: "live", titel: "Michael Patrick Kelly", ort: "W\u00fcrth Open Air, K\u00fcnzelsau (DE)", link: "https://www.michael-patrick-kelly.com/#s-tour" },
  { datum: "26.06.2027", typ: "live", titel: "Michael Patrick Kelly", ort: "BRITA-Arena, Wiesbaden (DE)", link: "https://www.michael-patrick-kelly.com/#s-tour" },
  { datum: "06.08.2027", typ: "live", titel: "Michael Patrick Kelly", ort: "Seebr\u00fccke, Heringsdorf (DE)", link: "https://www.michael-patrick-kelly.com/#s-tour" },
  { datum: "07.08.2027", typ: "live", titel: "Michael Patrick Kelly", ort: "EmslandArena, Lingen (DE)", link: "https://www.michael-patrick-kelly.com/#s-tour" },
  { datum: "08.08.2027", typ: "live", titel: "Michael Patrick Kelly", ort: "Autostadt, Wolfsburg (DE)", link: "https://www.michael-patrick-kelly.com/#s-tour" },
  { datum: "14.08.2027", typ: "live", titel: "Michael Patrick Kelly", ort: "Filmn\u00e4chte am Elbufer, Dresden (DE)", link: "https://www.michael-patrick-kelly.com/#s-tour" },
  { datum: "15.08.2027", typ: "live", titel: "Michael Patrick Kelly", ort: "Schlossplatz, Coburg (DE)", link: "https://www.michael-patrick-kelly.com/#s-tour" },
  { datum: "16.04.2027", typ: "live", titel: "Pars Momentum \u00b7 SCH\u00d8N Konferenz", ort: "Kongress am Park, Augsburg (DE)", link: "https://schoenkonferenz.org/" },
  { datum: "17.04.2027", typ: "live", titel: "Pars Momentum \u00b7 SCH\u00d8N Konferenz", ort: "Kongress am Park, Augsburg (DE)", link: "https://schoenkonferenz.org/" },
  { datum: "18.04.2027", typ: "live", titel: "Pars Momentum \u00b7 SCH\u00d8N Konferenz", ort: "Kongress am Park, Augsburg (DE)", link: "https://schoenkonferenz.org/" },
  { datum: "09.10.2026", typ: "live", titel: "Impulso Tenors", ort: "V\u00f6cklabruck (AT)", link: "https://www.oeticket.com/event/impulso-tenors-classical-crossover-voecklabruck-stadtsaal-21902165/" },
  { datum: "15.10.2026", typ: "live", titel: "Johannes Hartl Tour", ort: "Augsburg (DE)", link: "https://johanneshartl.org/endlichankommen/#tickets" },
  { datum: "16.10.2026", typ: "live", titel: "Johannes Hartl Tour", ort: "Stuttgart (DE)", link: "https://johanneshartl.org/endlichankommen/#tickets" },
  { datum: "17.10.2026", typ: "live", titel: "Johannes Hartl Tour", ort: "Freiburg (DE)", link: "https://johanneshartl.org/endlichankommen/#tickets" },
  { datum: "12.11.2026", typ: "live", titel: "Johannes Hartl Tour", ort: "Mannheim (DE)", link: "https://johanneshartl.org/endlichankommen/#tickets" },
  { datum: "13.11.2026", typ: "live", titel: "Johannes Hartl Tour", ort: "Trier (DE)", link: "https://johanneshartl.org/endlichankommen/#tickets" },
  { datum: "17.11.2026", typ: "live", titel: "Red Wednesday", ort: "Votivkirche Wien (AT)" },
  { datum: "18.11.2026", typ: "live", titel: "Johannes Hartl Tour", ort: "D\u00fcsseldorf (DE)", link: "https://johanneshartl.org/endlichankommen/#tickets" },
  { datum: "19.11.2026", typ: "live", titel: "Johannes Hartl Tour", ort: "Karlsruhe (DE)", link: "https://johanneshartl.org/endlichankommen/#tickets" },
  { datum: "20.11.2026", typ: "live", titel: "Johannes Hartl Tour", ort: "W\u00fcrzburg (DE)", link: "https://johanneshartl.org/endlichankommen/#tickets" },
  { datum: "21.11.2026", typ: "live", titel: "Johannes Hartl Tour", ort: "Regensburg (DE)", link: "https://johanneshartl.org/endlichankommen/#tickets" },
  { datum: "06.12.2026", typ: "live", titel: "Pars Momentum", ort: "M\u00fcnchen (DE)", link: "https://www.in-muenchen.de/events/pars-momentum.html#tickets" },
  { datum: "21.09.2026", typ: "studio", titel: "Studiosession", ort: "Vienna" },
  { datum: "14.09.2026", typ: "studio", titel: "Studiosession", ort: "Vienna" },
  { datum: "01.09.2026", typ: "studio", titel: "Studiosession", ort: "Vienna" },
  { datum: "27.08.2026", typ: "studio", titel: "Studiosession", ort: "Vienna" },
  { datum: "19.08.2026", bis: "23.08.2026", typ: "live", titel: "Summer Tour, Michael Patrick Kelly" },
  { datum: "11.08.2026", bis: "12.08.2026", typ: "studio", titel: "Studiosession", ort: "Vienna" },
  { datum: "31.07.2026", bis: "06.08.2026", typ: "live", titel: "Summer Tour, Michael Patrick Kelly" },
  { datum: "22.07.2026", bis: "27.07.2026", typ: "live", titel: "Summer Tour, Michael Patrick Kelly" },
  { datum: "10.07.2026", bis: "12.07.2026", typ: "live", titel: "Summer Tour, Michael Patrick Kelly" },
  { datum: "25.06.2026", typ: "studio", titel: "Studiosession", ort: "Vienna" },
  { datum: "23.06.2026", typ: "studio", titel: "Studiosession", ort: "Vienna" },
  { datum: "19.06.2026", bis: "21.06.2026", typ: "live", titel: "Pars Momentum & Veronika Lohmer", ort: "Augsburg" },
  { datum: "08.06.2026", bis: "15.06.2026", typ: "live", titel: "Michael Patrick Kelly", ort: "Loreley" },
  { datum: "05.06.2026", typ: "studio", titel: "Studiosession", ort: "Vienna" },
  { datum: "02.06.2026", typ: "studio", titel: "Studiosession", ort: "Vienna" },
  { datum: "29.05.2026", typ: "live", titel: "Pars Momentum", ort: "Vienna" },
  { datum: "28.05.2026", typ: "studio", titel: "Studiosession", ort: "Vienna" },
  { datum: "18.05.2026", bis: "22.05.2026", typ: "studio", titel: "Studiosession", ort: "Vienna" },
  { datum: "14.04.2026", bis: "09.05.2026", typ: "live", titel: "Traces Arena Tour, Michael Patrick Kelly" },
  { datum: "11.03.2026", bis: "26.03.2026", typ: "live", titel: "Traces Tour, Michael Patrick Kelly" },
  { datum: "03.03.2026", bis: "07.03.2026", typ: "studio", titel: "Studiosession", ort: "Augsburg" },
  { datum: "10.02.2026", bis: "12.02.2026", typ: "studio", titel: "Studiosession", ort: "Vienna" },
  { datum: "18.01.2026", bis: "22.01.2026", typ: "studio", titel: "Studiosession, DS Soundworks", ort: "Rothenberg" },
  { datum: "09.01.2026", typ: "live", titel: "ARD K\u00f6lner Treff, Michael Patrick Kelly" },
  { datum: "07.01.2026", bis: "08.01.2026", typ: "studio", titel: "Studiosession", ort: "Augsburg" },
  { datum: "02.01.2026", bis: "06.01.2026", typ: "live", titel: "MEHR | The Sound Of Joy", ort: "Augsburg" },
];
