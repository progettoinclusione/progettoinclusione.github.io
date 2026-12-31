/* Progetto Inclusione · Hero C2, carosello 3D swipe, anteprima formati e lettore web unico */

(function () {
  'use strict';

  const STORAGE_KEY = 'inclusione-theme';
  const READER_KEY = 'inclusione-reader';
  const READER_DEFAULT = 17;

  const VOLUMES = [
    {
      id: 'fasi',
      short: 'Fasi della vita',
      kicker: 'Lavoro e ciclo di vita',
      title: 'Fasi della vita e lavoro',
      spine: '#35508c',
      spinePx: 22,
      cover: '_risorse/copertine/Fasi-della-vita-e-lavoro.jpg?v=202701g',
      desc: 'Come cambiano energie, sonno, ormoni, attenzione e carichi familiari dai primi passi nel lavoro fino alla pensione.',
      formats: {
        color: 'Fasi-della-vita-e-lavoro/Fasi-della-vita-e-lavoro.pdf',
        bw: 'Fasi-della-vita-e-lavoro/Fasi-della-vita-e-lavoro-stampa-bn.pdf',
        easy: 'Fasi-della-vita-e-lavoro/Fasi-della-vita-e-lavoro-alta-leggibilita.pdf',
        'easy-print': 'Fasi-della-vita-e-lavoro/Fasi-della-vita-e-lavoro-alta-leggibilita-stampa.pdf',
        md: 'Fasi-della-vita-e-lavoro/Fasi-della-vita-e-lavoro.md'
      },
      toc: [
        '1. Premessa: perché parlare di fasi della vita sul lavoro',
        '2. Basi trasversali: corpo, mente e ormoni lungo tutta la vita lavorativa',
        '3. Fase 1. Giovinezza e ingresso nel mondo del lavoro (da circa 18 a 29 anni)',
        '4. Fase 2. Età adulta centrale, consolidamento e carichi di vita (da circa 30 a 45 anni)',
        '5. Fase 3. Mezza età e grandi transizioni ormonali (da circa 45 a 55+ anni)',
        '6. Fase 4. Maturità lavorativa, avanzare dell’età e pre-pensionamento (da circa 55 anni fino all’uscita)',
        '7. Dalla percezione alla relazione: guida pratica per persone, squadre e chi coordina',
        '8. Strumenti per RSA, RLS, sindacato, RSPP e organizzazione',
        '9. Glossario essenziale e dubbi frequenti',
        '10. Metodo, fonti di riferimento e trasparenza'
      ]
    },
    {
      id: 'caregiver',
      short: 'Caregiver e lutto',
      kicker: 'Cura e sostegno',
      title: 'Caregiver, carichi di cura e lutto nella vita quotidiana e sul lavoro',
      spine: '#1f6b5c',
      spinePx: 16,
      cover: '_risorse/copertine/Caregiver-carichi-di-cura-e-lutto-nella-vita-quotidiana-e-sul-lavoro.jpg?v=202701g',
      desc: 'Assistenza ai familiari, carico mentale invisibile, emergenze domestiche, elaborazione del lutto, sostegno discreto della squadra e tutele di legge.',
      formats: {
        color: 'Caregiver-carichi-di-cura-e-lutto-nella-vita-quotidiana-e-sul-lavoro/Caregiver-carichi-di-cura-e-lutto-nella-vita-quotidiana-e-sul-lavoro.pdf',
        bw: 'Caregiver-carichi-di-cura-e-lutto-nella-vita-quotidiana-e-sul-lavoro/Caregiver-carichi-di-cura-e-lutto-nella-vita-quotidiana-e-sul-lavoro-stampa-bn.pdf',
        easy: 'Caregiver-carichi-di-cura-e-lutto-nella-vita-quotidiana-e-sul-lavoro/Caregiver-carichi-di-cura-e-lutto-nella-vita-quotidiana-e-sul-lavoro-alta-leggibilita.pdf',
        'easy-print': 'Caregiver-carichi-di-cura-e-lutto-nella-vita-quotidiana-e-sul-lavoro/Caregiver-carichi-di-cura-e-lutto-nella-vita-quotidiana-e-sul-lavoro-alta-leggibilita-stampa.pdf',
        md: 'Caregiver-carichi-di-cura-e-lutto-nella-vita-quotidiana-e-sul-lavoro/Caregiver-carichi-di-cura-e-lutto-nella-vita-quotidiana-e-sul-lavoro.md'
      },
      toc: [
        '1. Premessa: prendersi cura di chi sta male e attraversare un lutto mentre si lavora',
        '2. Il carico di cura quotidiano: fatica fisica, carico mentale e rischio di esaurimento',
        '3. Emergenze familiari, ricoveri e imprevisti: come reggere senza restare soli',
        '4. Lutto nella vita quotidiana e sul lavoro: oltre i luoghi comuni delle «cinque fasi»',
        '5. Rientrare al lavoro dopo un lutto o una fase acuta di assistenza',
        '6. Sostenere senza invadere: cosa possono fare colleghi, squadre e chi coordina',
        '7. Dalla percezione alla relazione: guida pratica per persone, squadre e chi coordina',
        '8. Quadro normativo italiano, permessi, congedi e figure di tutela sul lavoro',
        '9. Glossario essenziale e dubbi frequenti',
        '10. Metodo, fonti di riferimento e trasparenza'
      ]
    },
    {
      id: 'neuro',
      short: 'Neurodivergenze',
      kicker: 'Mente e attenzione',
      title: 'Neurodivergenze nella vita quotidiana e sul lavoro',
      spine: '#5c438a',
      spinePx: 18,
      cover: '_risorse/copertine/Neurodivergenze-nella-vita-quotidiana-e-sul-lavoro.jpg?v=202701g',
      desc: 'ADHD, spettro autistico, DSA, stimoli sensoriali, comunicazione chiara e accorgimenti concreti per la vita di tutti i giorni.',
      formats: {
        color: 'Neurodivergenze-nella-vita-quotidiana-e-sul-lavoro/Neurodivergenze-nella-vita-quotidiana-e-sul-lavoro.pdf',
        bw: 'Neurodivergenze-nella-vita-quotidiana-e-sul-lavoro/Neurodivergenze-nella-vita-quotidiana-e-sul-lavoro-stampa-bn.pdf',
        easy: 'Neurodivergenze-nella-vita-quotidiana-e-sul-lavoro/Neurodivergenze-nella-vita-quotidiana-e-sul-lavoro-alta-leggibilita.pdf',
        'easy-print': 'Neurodivergenze-nella-vita-quotidiana-e-sul-lavoro/Neurodivergenze-nella-vita-quotidiana-e-sul-lavoro-alta-leggibilita-stampa.pdf',
        md: 'Neurodivergenze-nella-vita-quotidiana-e-sul-lavoro/Neurodivergenze-nella-vita-quotidiana-e-sul-lavoro.md'
      },
      toc: [
        '1. Premessa: che cosa significa neurodivergenza',
        '2. Come funzionano attenzione, funzioni esecutive, stimoli sensoriali e masking',
        '3. ADHD in età adulta: attenzione, tempo, energia e vita quotidiana',
        '4. Spettro autistico in età adulta: comunicazione, prevedibilità e ambienti',
        '5. DSA (dislessia, disortografia, disgrafia, discalculia) nella vita adulta e sul lavoro',
        '6. Accessibilità pratica: comunicazione chiara, riunioni, testi e ambiente sensoriale',
        '7. Dalla percezione alla relazione: guida pratica per persone, squadre e chi coordina',
        '8. Tutele, accomodamenti ragionevoli e strumenti sul lavoro',
        '9. Glossario essenziale e dubbi frequenti',
        '10. Metodo, fonti di riferimento e trasparenza'
      ]
    },
    {
      id: 'disabilita',
      short: 'Disabilità',
      kicker: 'Salute e accessibilità',
      title: 'Disabilità, condizioni invisibili e salute mentale sul lavoro',
      spine: '#266173',
      spinePx: 16,
      cover: '_risorse/copertine/Disabilita-condizioni-invisibili-e-salute-mentale-sul-lavoro.jpg?v=202701g',
      desc: 'Barriere quotidiane, condizioni croniche, percorsi di cura, rientro dopo assenze lunghe, spazi e documenti accessibili.',
      formats: {
        color: 'Disabilita-condizioni-invisibili-e-salute-mentale-sul-lavoro/Disabilita-condizioni-invisibili-e-salute-mentale-sul-lavoro.pdf',
        bw: 'Disabilita-condizioni-invisibili-e-salute-mentale-sul-lavoro/Disabilita-condizioni-invisibili-e-salute-mentale-sul-lavoro-stampa-bn.pdf',
        easy: 'Disabilita-condizioni-invisibili-e-salute-mentale-sul-lavoro/Disabilita-condizioni-invisibili-e-salute-mentale-sul-lavoro-alta-leggibilita.pdf',
        'easy-print': 'Disabilita-condizioni-invisibili-e-salute-mentale-sul-lavoro/Disabilita-condizioni-invisibili-e-salute-mentale-sul-lavoro-alta-leggibilita-stampa.pdf',
        md: 'Disabilita-condizioni-invisibili-e-salute-mentale-sul-lavoro/Disabilita-condizioni-invisibili-e-salute-mentale-sul-lavoro.md'
      },
      toc: [
        '1. Premessa: guardare le barriere, non solo la persona',
        '2. Disabilità visibili e barriere quotidiane: oltre i luoghi comuni',
        '3. Condizioni invisibili e patologie croniche sul lavoro',
        '4. Salute mentale sul lavoro: stress, burn-out, ansia, depressione e percorsi di cura',
        '5. Assenze lunghe, terapie salvavita e rientro graduale al lavoro',
        '6. Accessibilità pratica: spazi, postazioni, vista, udito e documenti',
        '7. Dalla percezione alla relazione: guida pratica per persone, squadre e chi coordina',
        '8. Quadro normativo, accomodamenti ragionevoli e figure di tutela',
        '9. Glossario essenziale e dubbi frequenti',
        '10. Metodo, fonti di riferimento e trasparenza'
      ]
    },
    {
      id: 'corpi',
      short: 'Corpi e aspetto',
      kicker: 'Corpi e dignità',
      title: 'Corpi, aspetto fisico e stigma corporeo',
      spine: '#9c3b3b',
      spinePx: 16,
      cover: '_risorse/copertine/Corpi-aspetto-fisico-e-stigma-corporeo.jpg?v=202701g',
      desc: 'Pregiudizio legato al peso, differenze visibili, commenti non richiesti su corpo, cibo e sfera riproduttiva, ergonomia e DPI su misura.',
      formats: {
        color: 'Corpi-aspetto-fisico-e-stigma-corporeo/Corpi-aspetto-fisico-e-stigma-corporeo.pdf',
        bw: 'Corpi-aspetto-fisico-e-stigma-corporeo/Corpi-aspetto-fisico-e-stigma-corporeo-stampa-bn.pdf',
        easy: 'Corpi-aspetto-fisico-e-stigma-corporeo/Corpi-aspetto-fisico-e-stigma-corporeo-alta-leggibilita.pdf',
        'easy-print': 'Corpi-aspetto-fisico-e-stigma-corporeo/Corpi-aspetto-fisico-e-stigma-corporeo-alta-leggibilita-stampa.pdf',
        md: 'Corpi-aspetto-fisico-e-stigma-corporeo/Corpi-aspetto-fisico-e-stigma-corporeo.md'
      },
      toc: [
        '1. Premessa: corpi diversi, pregiudizi invisibili e dignità quotidiana',
        '2. Stigma legato al peso: miti, evidenze scientifiche e impatto sul lavoro',
        '3. Differenze visibili: pelle, capelli, cicatrici, statura e segni delle terapie',
        '4. Commenti non richiesti su corpo, cibo, salute e sfera riproduttiva',
        '5. Il mito del «corpo standard»: ergonomia, postazioni, divise e DPI su misura',
        '6. Pregiudizio estetico nella selezione, nella valutazione e nel contatto con il pubblico',
        '7. Dalla percezione alla relazione: guida pratica per persone, squadre e chi coordina',
        '8. Quadro normativo, tutela della salute e figure di riferimento sul lavoro',
        '9. Glossario essenziale e dubbi frequenti',
        '10. Metodo, fonti di riferimento e trasparenza'
      ]
    },
    {
      id: 'genere',
      short: 'Genere',
      kicker: 'Identità e relazioni',
      title: 'Genere, identità, orientamenti e relazioni',
      spine: '#853f64',
      spinePx: 12,
      cover: '_risorse/copertine/Genere-identita-orientamenti-e-relazioni.jpg?v=202701g',
      desc: 'Parole chiare e rispettose su caratteristiche sessuali, identità ed espressione di genere, orientamenti e modelli relazionali.',
      formats: {
        color: 'Genere-identita-orientamenti-e-relazioni/Genere-identita-orientamenti-e-relazioni.pdf',
        bw: 'Genere-identita-orientamenti-e-relazioni/Genere-identita-orientamenti-e-relazioni-stampa-bn.pdf',
        easy: 'Genere-identita-orientamenti-e-relazioni/Genere-identita-orientamenti-e-relazioni-alta-leggibilita.pdf',
        'easy-print': 'Genere-identita-orientamenti-e-relazioni/Genere-identita-orientamenti-e-relazioni-alta-leggibilita-stampa.pdf',
        md: 'Genere-identita-orientamenti-e-relazioni/Genere-identita-orientamenti-e-relazioni.md'
      },
      toc: [
        'Perché questa guida',
        'Il punto di partenza: cinque dimensioni distinte',
        '1. Sesso e caratteristiche sessuali',
        '2. Identità di genere',
        '3. Espressione di genere',
        '4. Affermazione di genere',
        '5. Orientamento sessuale e orientamento romantico',
        '6. Altre forme di attrazione',
        '7. Modelli relazionali',
        '8. Termini trasversali e acronimo LGBTQIA+',
        'Dubbi frequenti, chiariti in breve',
        'Pronomi e lingua italiana: come orientarsi con naturalezza',
        'Buone pratiche di rispetto',
        'Fonti e trasparenza editoriale'
      ]
    },
    {
      id: 'culture',
      short: 'Culture e lingue',
      kicker: 'Convivenza e culture',
      title: 'Culture, provenienze, lingue e religioni nella convivenza quotidiana',
      spine: '#8f5127',
      spinePx: 18,
      cover: '_risorse/copertine/Culture-provenienze-lingue-e-religioni-nella-convivenza-quotidiana.jpg?v=202701g',
      desc: 'Stili comunicativi diretti e indiretti, fatica della seconda lingua, stereotipi quotidiani, festività, alimentazione, pratiche religiose e tutele.',
      formats: {
        color: 'Culture-provenienze-lingue-e-religioni-nella-convivenza-quotidiana/Culture-provenienze-lingue-e-religioni-nella-convivenza-quotidiana.pdf',
        bw: 'Culture-provenienze-lingue-e-religioni-nella-convivenza-quotidiana/Culture-provenienze-lingue-e-religioni-nella-convivenza-quotidiana-stampa-bn.pdf',
        easy: 'Culture-provenienze-lingue-e-religioni-nella-convivenza-quotidiana/Culture-provenienze-lingue-e-religioni-nella-convivenza-quotidiana-alta-leggibilita.pdf',
        'easy-print': 'Culture-provenienze-lingue-e-religioni-nella-convivenza-quotidiana/Culture-provenienze-lingue-e-religioni-nella-convivenza-quotidiana-alta-leggibilita-stampa.pdf',
        md: 'Culture-provenienze-lingue-e-religioni-nella-convivenza-quotidiana/Culture-provenienze-lingue-e-religioni-nella-convivenza-quotidiana.md'
      },
      toc: [
        '1. Premessa: convivere bene tra culture, lingue e provenienze diverse',
        '2. Stili comunicativi a confronto: diretto, indiretto, silenzi e feedback',
        '3. Lavorare in una seconda lingua: carico cognitivo, fiducia e sicurezza',
        '4. Stereotipi quotidiani, accenti, nomi e barriere invisibili',
        '5. Festività, alimentazione, abbigliamento e pratiche religiose',
        '6. Riconoscere e prevenire l’esclusione nei gruppi misti e nei momenti conviviali',
        '7. Dalla percezione alla relazione: guida pratica per persone, squadre e chi coordina',
        '8. Quadro normativo antidiscriminatorio, sicurezza linguistica e figure di tutela',
        '9. Glossario essenziale e dubbi frequenti',
        '10. Metodo, fonti di riferimento e trasparenza'
      ]
    },
    {
      id: 'pari-opportunita',
      short: 'Origine e opportunità',
      kicker: 'Equità e percorsi',
      title: 'Origine socioeconomica, istruzione e pari opportunità',
      spine: '#7d5a12',
      spinePx: 16,
      cover: '_risorse/copertine/Origine-socioeconomica-istruzione-e-pari-opportunita.jpg?v=202701i',
      desc: 'Barriere legate a origine familiare e percorsi di studio, bias di classe nella selezione, costi nascosti del lavoro, equità tra ruoli operativi e d’ufficio e tutele.',
      formats: {
        color: 'Origine-socioeconomica-istruzione-e-pari-opportunita/Origine-socioeconomica-istruzione-e-pari-opportunita.pdf',
        bw: 'Origine-socioeconomica-istruzione-e-pari-opportunita/Origine-socioeconomica-istruzione-e-pari-opportunita-stampa-bn.pdf',
        easy: 'Origine-socioeconomica-istruzione-e-pari-opportunita/Origine-socioeconomica-istruzione-e-pari-opportunita-alta-leggibilita.pdf',
        'easy-print': 'Origine-socioeconomica-istruzione-e-pari-opportunita/Origine-socioeconomica-istruzione-e-pari-opportunita-alta-leggibilita-stampa.pdf',
        md: 'Origine-socioeconomica-istruzione-e-pari-opportunita/Origine-socioeconomica-istruzione-e-pari-opportunita.md'
      },
      toc: [
        '1. Premessa: perché l’origine socioeconomica resta una barriera silenziosa',
        '2. Mobilità sociale e istruzione in Italia: cosa dicono i dati OCSE e ISTAT',
        '3. Affinità culturale e bias di classe nei colloqui e nelle carriere',
        '4. Percorsi non universitari, lavori operativi e lavori d’ufficio: dignità senza gerarchie umane',
        '5. Costi nascosti del lavoro: tirocini, anticipi spese, trasporti, reti informali e abbigliamento',
        '6. Trasparenza nei criteri, nelle retribuzioni e nell’accesso a formazione e crescita',
        '7. Dalla percezione alla relazione: guida pratica per persone, squadre e chi coordina',
        '8. Quadro costituzionale, trasparenza retributiva, divieti di indagine e figure di tutela',
        '9. Glossario essenziale e dubbi frequenti',
        '10. Metodo, fonti di riferimento e trasparenza'
      ]
    },
    {
      id: 'accessibilita',
      short: 'Accessibilità e chiarezza',
      kicker: 'Accessibilità e testi',
      title: 'Accessibilità pratica e comunicazione chiara',
      spine: '#723c7a',
      spinePx: 16,
      cover: '_risorse/copertine/Accessibilita-pratica-e-comunicazione-chiara.jpg?v=202701i',
      desc: 'Linguaggio chiaro, documenti, email, presentazioni e riunioni accessibili, sottotitoli, tecnologie assistive e norme italiane ed europee.',
      formats: {
        color: 'Accessibilita-pratica-e-comunicazione-chiara/Accessibilita-pratica-e-comunicazione-chiara.pdf',
        bw: 'Accessibilita-pratica-e-comunicazione-chiara/Accessibilita-pratica-e-comunicazione-chiara-stampa-bn.pdf',
        easy: 'Accessibilita-pratica-e-comunicazione-chiara/Accessibilita-pratica-e-comunicazione-chiara-alta-leggibilita.pdf',
        'easy-print': 'Accessibilita-pratica-e-comunicazione-chiara/Accessibilita-pratica-e-comunicazione-chiara-alta-leggibilita-stampa.pdf',
        md: 'Accessibilita-pratica-e-comunicazione-chiara/Accessibilita-pratica-e-comunicazione-chiara.md'
      },
      toc: [
        '1. Premessa: perché l’accessibilità e la chiarezza migliorano il lavoro di tutti',
        '2. Linguaggio chiaro (plain language) e carico cognitivo: i quattro principi ISO 24495-1',
        '3. Testi, email, circolari e documenti accessibili: struttura, tipografia e lettura da schermo',
        '4. Presentazioni, tabelle, grafici, immagini e testi alternativi',
        '5. Riunioni, videochiamate, sottotitoli e materiali audio-video senza barriere',
        '6. Tecnologie assistive nella pratica quotidiana: come collaborare senza attriti',
        '7. Dalla percezione alla relazione: guida pratica per persone, squadre e chi coordina',
        '8. Quadro normativo, standard tecnici e figure di tutela sul lavoro',
        '9. Glossario essenziale e dubbi frequenti',
        '10. Metodo, fonti di riferimento e trasparenza'
      ]
    },
    {
      id: 'digitale',
      short: 'Digitale e cambiamenti',
      kicker: 'Tecnologia e accesso',
      title: 'Divario digitale, nuove tecnologie e inclusione nei cambiamenti',
      spine: '#454294',
      spinePx: 16,
      cover: '_risorse/copertine/Divario-digitale-nuove-tecnologie-e-inclusione-nei-cambiamenti.jpg?v=202701i',
      desc: 'Competenze digitali oltre gli stereotipi d’età, tecnostress, introduzione equa di nuovi software e IA, accesso alle informazioni per chi non lavora al PC e tutele.',
      formats: {
        color: 'Divario-digitale-nuove-tecnologie-e-inclusione-nei-cambiamenti/Divario-digitale-nuove-tecnologie-e-inclusione-nei-cambiamenti.pdf',
        bw: 'Divario-digitale-nuove-tecnologie-e-inclusione-nei-cambiamenti/Divario-digitale-nuove-tecnologie-e-inclusione-nei-cambiamenti-stampa-bn.pdf',
        easy: 'Divario-digitale-nuove-tecnologie-e-inclusione-nei-cambiamenti/Divario-digitale-nuove-tecnologie-e-inclusione-nei-cambiamenti-alta-leggibilita.pdf',
        'easy-print': 'Divario-digitale-nuove-tecnologie-e-inclusione-nei-cambiamenti/Divario-digitale-nuove-tecnologie-e-inclusione-nei-cambiamenti-alta-leggibilita-stampa.pdf',
        md: 'Divario-digitale-nuove-tecnologie-e-inclusione-nei-cambiamenti/Divario-digitale-nuove-tecnologie-e-inclusione-nei-cambiamenti.md'
      },
      toc: [
        '1. Premessa: tecnologia utile per tutte le persone, non solo per chi la usa già bene',
        '2. Il divario digitale in Italia e in Europa: oltre lo stereotipo dell’età',
        '3. Tecnostress, sovraccarico di notifiche e fatica dei cambi continui di strumenti',
        '4. Introdurre nuovi software e intelligenza artificiale senza lasciare indietro nessuno',
        '5. Chi non lavora davanti a uno schermo: accesso equo a comunicazioni, cedolini, turni e formazione',
        '6. Affiancamento reciproco, diritto alla disconnessione e supervisione umana',
        '7. Dalla percezione alla relazione: guida pratica per persone, squadre e chi coordina',
        '8. Quadro normativo europeo e italiano, trasparenza algoritmica, controlli a distanza e figure di tutela',
        '9. Glossario essenziale e dubbi frequenti',
        '10. Metodo, fonti di riferimento e trasparenza'
      ]
    },
    {
      id: 'collaborazione',
      short: 'Disaccordo e feedback',
      kicker: 'Squadra e dialogo',
      title: 'Disaccordo, feedback e collaborazione nei gruppi di lavoro',
      spine: '#5a6328',
      spinePx: 16,
      cover: '_risorse/copertine/Disaccordo-feedback-e-collaborazione-nei-gruppi-di-lavoro.jpg?v=202701g',
      desc: 'Sicurezza psicologica, conflitto sul compito, feedback utile, bias nella valutazione, riunioni equilibrate e collaborazione tra presenza, turni e ibrido.',
      formats: {
        color: 'Disaccordo-feedback-e-collaborazione-nei-gruppi-di-lavoro/Disaccordo-feedback-e-collaborazione-nei-gruppi-di-lavoro.pdf',
        bw: 'Disaccordo-feedback-e-collaborazione-nei-gruppi-di-lavoro/Disaccordo-feedback-e-collaborazione-nei-gruppi-di-lavoro-stampa-bn.pdf',
        easy: 'Disaccordo-feedback-e-collaborazione-nei-gruppi-di-lavoro/Disaccordo-feedback-e-collaborazione-nei-gruppi-di-lavoro-alta-leggibilita.pdf',
        'easy-print': 'Disaccordo-feedback-e-collaborazione-nei-gruppi-di-lavoro/Disaccordo-feedback-e-collaborazione-nei-gruppi-di-lavoro-alta-leggibilita-stampa.pdf',
        md: 'Disaccordo-feedback-e-collaborazione-nei-gruppi-di-lavoro/Disaccordo-feedback-e-collaborazione-nei-gruppi-di-lavoro.md'
      },
      toc: [
        '1. Premessa: collaborare bene non significa pensarla allo stesso modo',
        '2. Disaccordo sul compito e conflitto sulla persona: riconoscere il confine',
        '3. Sicurezza psicologica, gestione dell’errore e scuse che funzionano',
        '4. Dare e ricevere feedback senza svalutare',
        '5. Bias nella valutazione del lavoro e delle persone',
        '6. Riunioni equilibrate, turni di parola e collaborazione tra presenza, turni e lavoro ibrido',
        '7. Dalla percezione alla relazione: guida pratica per persone, squadre e chi coordina',
        '8. Quadro organizzativo, rischi psicosociali e figure di tutela',
        '9. Glossario essenziale e dubbi frequenti',
        '10. Metodo, fonti di riferimento e trasparenza'
      ]
    },
    {
      id: 'confini',
      short: 'Confini e rispetto',
      kicker: 'Rispetto e tutela',
      title: 'Confini, rispetto e prevenzione di molestie e comportamenti ostili',
      spine: '#366846',
      spinePx: 18,
      cover: '_risorse/copertine/Confini-rispetto-e-prevenzione-di-molestie-e-comportamenti-ostili.jpg?v=202701g',
      desc: 'Dove finisce la battuta, molestie sessuali e morali, mobbing e straining, confini fisici e digitali, ruolo di chi assiste e canali di tutela.',
      formats: {
        color: 'Confini-rispetto-e-prevenzione-di-molestie-e-comportamenti-ostili/Confini-rispetto-e-prevenzione-di-molestie-e-comportamenti-ostili.pdf',
        bw: 'Confini-rispetto-e-prevenzione-di-molestie-e-comportamenti-ostili/Confini-rispetto-e-prevenzione-di-molestie-e-comportamenti-ostili-stampa-bn.pdf',
        easy: 'Confini-rispetto-e-prevenzione-di-molestie-e-comportamenti-ostili/Confini-rispetto-e-prevenzione-di-molestie-e-comportamenti-ostili-alta-leggibilita.pdf',
        'easy-print': 'Confini-rispetto-e-prevenzione-di-molestie-e-comportamenti-ostili/Confini-rispetto-e-prevenzione-di-molestie-e-comportamenti-ostili-alta-leggibilita-stampa.pdf',
        md: 'Confini-rispetto-e-prevenzione-di-molestie-e-comportamenti-ostili/Confini-rispetto-e-prevenzione-di-molestie-e-comportamenti-ostili.md'
      },
      toc: [
        '1. Premessa: confini chiari, rispetto e dignità sul lavoro',
        '2. Dove finisce la battuta: inciviltà quotidiana, umorismo ostile e scivolamento',
        '3. Molestie sessuali, molestie morali e comportamenti ostili',
        '4. Mobbing, straining e ambiente di lavoro stressogeno',
        '5. Confini fisici, digitali e molestie da parte di terzi',
        '6. Il ruolo attivo di chi assiste: rompere il silenzio in sicurezza',
        '7. Dalla percezione alla relazione: guida pratica per persone, squadre e chi coordina',
        '8. Quadro normativo, canali di tutela e prevenzione in azienda',
        '9. Glossario essenziale e dubbi frequenti',
        '10. Metodo, fonti di riferimento e trasparenza'
      ]
    }
  ];

  const FORMATS = [
    { id: 'color', label: 'A colori', modeLabel: 'Edizione a colori', btn: 'Scarica PDF a colori', action: 'Scarica' },
    { id: 'bw', label: 'Stampa B/N', modeLabel: 'Stampa bianco e nero', btn: 'Scarica stampa B/N', action: 'Scarica' },
    { id: 'easy', label: 'Alta leggibilità', modeLabel: 'Alta leggibilità', btn: 'Scarica alta leggibilità', action: 'Scarica' },
    { id: 'easy-print', label: 'Alta legg. stampa', modeLabel: 'Alta leggibilità stampa', btn: 'Scarica alta legg. B/N', action: 'Scarica' },
    { id: 'md', label: 'Solo testo', modeLabel: 'Solo testo', btn: 'Apri versione testo', action: 'Apri' }
  ];

  const state = {
    idx: 0,
    ringStep: 0,
    fmt: 'color',
    previewFmt: 'color',
    theme: readSavedTheme(),
    dlgIdx: 0,
    dlgTab: 'toc',
    dlgScrollHeading: null,
    reader: readReaderPrefs()
  };

  const mdCache = new Map();
  let tocObserver = null;

  const root = document.documentElement;
  const metaScheme = document.querySelector('meta[name="color-scheme"]');
  const heroSection = document.getElementById('vetrina');
  const formatiSection = document.getElementById('formati');
  const heroCarousel = document.getElementById('hero-carousel');
  const heroRing = document.getElementById('hero-ring');
  const dockGrid = document.getElementById('hero-dock-grid');
  const dockPrev = document.getElementById('dock-prev');
  const dockNext = document.getElementById('dock-next');
  const dialog = document.getElementById('book-dialog');
  const dlgContent = document.getElementById('dlg-content');
  const dlgProgress = document.getElementById('dlg-progress');
  const dlgProgressBar = document.getElementById('dlg-progress-bar');
  const themePop = document.getElementById('theme-popover');
  const themeTrigger = document.getElementById('theme-trigger');

  const dockOriginals = dockGrid ? Array.from(dockGrid.querySelectorAll('.dock-btn')) : [];
  const dockLoop = { setWidth: 0, timer: null, firstMid: dockOriginals[0] || null, firstNext: null };
  if (dockGrid && dockOriginals.length > 1) {
    const prevFrag = document.createDocumentFragment();
    const nextFrag = document.createDocumentFragment();
    dockOriginals.forEach((orig, idx) => {
      const cPrev = orig.cloneNode(true);
      cPrev.dataset.dockClone = 'prev';
      cPrev.setAttribute('aria-hidden', 'true');
      cPrev.setAttribute('tabindex', '-1');
      prevFrag.appendChild(cPrev);

      const cNext = orig.cloneNode(true);
      cNext.dataset.dockClone = 'next';
      cNext.setAttribute('aria-hidden', 'true');
      cNext.setAttribute('tabindex', '-1');
      if (idx === 0) dockLoop.firstNext = cNext;
      nextFrag.appendChild(cNext);
    });
    dockGrid.insertBefore(prevFrag, dockOriginals[0]);
    dockGrid.appendChild(nextFrag);
  }

  function readSavedTheme() {
    try {
      const val = localStorage.getItem(STORAGE_KEY);
      if (val === 'light' || val === 'dark' || val === 'easy' || val === 'auto') return val;
    } catch (e) {}
    return 'auto';
  }

  function defaultReaderFromTheme(themeOverride) {
    const t = themeOverride || readSavedTheme();
    const prefersDark = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
    if (t === 'easy') return { size: 19, font: 'sans', surface: 'cream', wide: true };
    if (t === 'dark' || (t === 'auto' && prefersDark)) return { size: READER_DEFAULT, font: 'sans', surface: 'dark', wide: false };
    return { size: READER_DEFAULT, font: 'sans', surface: 'white', wide: false };
  }

  function readReaderPrefs() {
    try {
      const raw = localStorage.getItem(READER_KEY);
      if (raw) {
        const p = JSON.parse(raw);
        return {
          size: Math.min(24, Math.max(15, Number(p.size) || READER_DEFAULT)),
          font: p.font === 'serif' ? 'serif' : 'sans',
          surface: (p.surface === 'cream' || p.surface === 'dark') ? p.surface : 'white',
          wide: Boolean(p.wide)
        };
      }
    } catch (e) {}
    return defaultReaderFromTheme();
  }

  function saveReaderPrefs() {
    try { localStorage.setItem(READER_KEY, JSON.stringify(state.reader)); } catch (e) {}
  }

  function hasSavedReaderPrefs() {
    try { return Boolean(localStorage.getItem(READER_KEY)); } catch (e) { return false; }
  }

  function setThemeState(theme, persist) {
    state.theme = theme;
    root.setAttribute('data-theme', theme);
    if (metaScheme) {
      if (theme === 'light' || theme === 'easy') metaScheme.setAttribute('content', 'light');
      else if (theme === 'dark') metaScheme.setAttribute('content', 'dark');
      else metaScheme.setAttribute('content', 'light dark');
    }
    if (persist) {
      try {
        if (theme === 'auto') localStorage.removeItem(STORAGE_KEY);
        else localStorage.setItem(STORAGE_KEY, theme);
      } catch (e) {}
    }
    document.querySelectorAll('.theme-opt').forEach((btn) => {
      const active = btn.dataset.setTheme === theme;
      btn.setAttribute('aria-pressed', active ? 'true' : 'false');
      const chk = btn.querySelector('.theme-check');
      if (chk) chk.innerHTML = active ? '<svg class="icon" aria-hidden="true"><use href="#icon-check"></use></svg>' : '';
    });
    const themeIcons = { auto: '#icon-system', light: '#icon-sun', dark: '#icon-moon', easy: '#icon-glasses' };
    const trigUse = themeTrigger ? themeTrigger.querySelector('use') : null;
    if (trigUse) trigUse.setAttribute('href', themeIcons[theme] || '#icon-sun');
    if (typeof refreshDockLoop === 'function') requestAnimationFrame(refreshDockLoop);
  }

  function applyTheme(theme, persist) {
    const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (persist && !reduce && typeof document.startViewTransition === 'function') {
      document.startViewTransition(() => setThemeState(theme, true));
      return;
    }
    setThemeState(theme, persist);
  }

  function escapeHtml(str) {
    return str
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  function safeUrl(raw) {
    const u = raw.trim();
    return /^(https?:\/\/|mailto:)/i.test(u) ? u : null;
  }

  function formatInline(raw) {
    const tokens = [];
    const stash = (html) => {
      const key = '\u0000T' + tokens.length + '\u0000';
      tokens.push(html);
      return key;
    };
    let s = escapeHtml(raw);
    s = s.replace(/`([^`]+)`/g, (_, code) => stash('<code>' + code + '</code>'));
    s = s.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (_, label, url) => {
      const ok = safeUrl(url.replace(/&amp;/g, '&'));
      return ok ? stash('<a href="' + escapeHtml(ok) + '" target="_blank" rel="noopener noreferrer">' + label + '</a>') : label;
    });
    s = s.replace(/(https?:\/\/[^\s<)»]+)/g, (m) => {
      const trimmed = m.replace(/[.,;:!?]+$/, '');
      const punct = m.slice(trimmed.length);
      const ok = safeUrl(trimmed.replace(/&amp;/g, '&'));
      return ok ? stash('<a href="' + escapeHtml(ok) + '" target="_blank" rel="noopener noreferrer">' + trimmed + '</a>') + punct : m;
    });
    s = s.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
    s = s.replace(/\*([^*\n]+)\*/g, '<em>$1</em>');
    s = s.replace(/(?<!\w)\[(\d{1,3})\](?!\()/g, '<sup class="cite">[$1]</sup>');
    return s.replace(/\u0000T(\d+)\u0000/g, (_, i) => tokens[Number(i)]);
  }

  function splitTableRow(line) {
    let t = line.trim();
    if (t.startsWith('|')) t = t.slice(1);
    if (t.endsWith('|')) t = t.slice(0, -1);
    return t.split('|').map((c) => c.trim());
  }

  function isTableSep(line) {
    return /^\|?[\s:-]+\|[\s|:-]*$/.test(line.trim()) && line.includes('-');
  }

  function parseGuideMarkdown(rawText) {
    const lines = rawText.replace(/\r\n?/g, '\n').split('\n');
    const out = [];
    const headings = [];
    let i = 0;

    while (i < lines.length && lines[i].trim() === '') i++;
    if (i < lines.length && lines[i].startsWith('# ')) i++;
    while (i < lines.length) {
      const t = lines[i].trim();
      if (t === '' || t.startsWith('>') || t.startsWith('### ') || t === '---' || /^\*[^*].*[^*]\*$/.test(t)) i++;
      else break;
    }

    let skippingToc = false;
    let para = [];
    const flushPara = () => {
      if (para.length) {
        out.push('<p>' + formatInline(para.join(' ')) + '</p>');
        para = [];
      }
    };

    while (i < lines.length) {
      const trimmed = lines[i].trim();
      if (trimmed.startsWith('## ')) {
        flushPara();
        const title = trimmed.slice(3).trim();
        if (/^indice dei capitoli$/i.test(title)) { skippingToc = true; i++; continue; }
        skippingToc = false;
        const hid = 'sec-' + headings.length;
        headings.push({ id: hid, title });
        out.push('<h2 id="' + hid + '">' + formatInline(title) + '</h2>');
        i++; continue;
      }
      if (skippingToc) { i++; continue; }
      if (trimmed === '') { flushPara(); i++; continue; }
      if (/^---+$/.test(trimmed)) { flushPara(); out.push('<hr>'); i++; continue; }
      if (trimmed.startsWith('### ')) { flushPara(); out.push('<h3>' + formatInline(trimmed.slice(4).trim()) + '</h3>'); i++; continue; }
      if (trimmed.startsWith('#### ')) { flushPara(); out.push('<h4>' + formatInline(trimmed.slice(5).trim()) + '</h4>'); i++; continue; }
      if (trimmed.startsWith('>')) {
        flushPara();
        const qLines = [];
        while (i < lines.length && lines[i].trim().startsWith('>')) {
          qLines.push(lines[i].trim().replace(/^>\s?/, ''));
          i++;
        }
        const qBlocks = [];
        let qp = [];
        qLines.forEach((ql) => {
          if (ql === '') { if (qp.length) { qBlocks.push('<p>' + formatInline(qp.join(' ')) + '</p>'); qp = []; } }
          else qp.push(ql);
        });
        if (qp.length) qBlocks.push('<p>' + formatInline(qp.join(' ')) + '</p>');
        out.push('<blockquote>' + qBlocks.join('') + '</blockquote>');
        continue;
      }
      if (trimmed.includes('|') && i + 1 < lines.length && isTableSep(lines[i + 1])) {
        flushPara();
        const headers = splitTableRow(trimmed);
        i += 2;
        const rows = [];
        while (i < lines.length && lines[i].trim().includes('|') && lines[i].trim() !== '') {
          rows.push(splitTableRow(lines[i]));
          i++;
        }
        let html = '<div class="reader-table-wrap"><table><thead><tr>';
        headers.forEach((h) => { html += '<th scope="col">' + formatInline(h) + '</th>'; });
        html += '</tr></thead><tbody>';
        rows.forEach((r) => {
          html += '<tr>';
          headers.forEach((_, ci) => { html += '<td>' + formatInline(r[ci] || '') + '</td>'; });
          html += '</tr>';
        });
        html += '</tbody></table></div>';
        out.push(html);
        continue;
      }
      if (/^[-*]\s+/.test(trimmed)) {
        flushPara();
        const items = [];
        while (i < lines.length && /^[-*]\s+/.test(lines[i].trim())) {
          const item = lines[i].trim().replace(/^[-*]\s+/, '');
          const chk = item.match(/^\[([ xX])\]\s+(.*)$/);
          if (chk) items.push('<li class="reader-check">' + (chk[1].toLowerCase() === 'x' ? '☑ ' : '☐ ') + formatInline(chk[2]) + '</li>');
          else items.push('<li>' + formatInline(item) + '</li>');
          i++;
        }
        out.push('<ul>' + items.join('') + '</ul>');
        continue;
      }
      if (/^\d+\.\s+/.test(trimmed)) {
        flushPara();
        const items = [];
        while (i < lines.length && /^\d+\.\s+/.test(lines[i].trim())) {
          items.push('<li>' + formatInline(lines[i].trim().replace(/^\d+\.\s+/, '')) + '</li>');
          i++;
        }
        out.push('<ol>' + items.join('') + '</ol>');
        continue;
      }
      para.push(trimmed);
      i++;
    }
    flushPara();
    return { html: out.join('\n'), headings };
  }

  function renderPreview() {
    const v = VOLUMES[state.idx];
    const f = FORMATS.find((x) => x.id === state.previewFmt) || FORMATS[0];
    const sheet = document.getElementById('page-preview');
    const modeLabel = document.getElementById('sheet-mode-label');
    const cta = document.getElementById('preview-dl-link');
    const ctaLabel = document.getElementById('preview-dl-label');
    if (sheet) sheet.setAttribute('data-mode', f.id);
    if (modeLabel) modeLabel.textContent = f.modeLabel;
    if (cta) cta.setAttribute('href', v.formats[f.id]);
    if (ctaLabel) ctaLabel.textContent = (f.id === 'md' ? 'Apri ' : 'Scarica ') + v.short + ' · ' + f.label;
    document.querySelectorAll('[data-preview-fmt]').forEach((btn) => {
      btn.setAttribute('aria-pressed', btn.dataset.previewFmt === f.id ? 'true' : 'false');
    });
  }

  function renderHero() {
    const v = VOLUMES[state.idx];
    const f = FORMATS.find((x) => x.id === state.fmt) || FORMATS[0];

    if (heroSection) heroSection.setAttribute('data-vol', v.id);
    if (formatiSection) formatiSection.setAttribute('data-vol', v.id);
    document.getElementById('hero-kicker').textContent = v.kicker;
    document.getElementById('hero-title').textContent = v.title;
    document.getElementById('hero-desc').textContent = v.desc;
    document.getElementById('hero-counter').textContent = v.short;

    const dl = document.getElementById('hero-download');
    const dlLabel = document.getElementById('hero-download-label');
    const dlUse = dl ? dl.querySelector('use') : null;
    if (dlLabel) dlLabel.textContent = f.btn;
    if (dlUse) dlUse.setAttribute('href', f.id === 'md' ? '#icon-file-lines' : '#icon-download');
    dl.setAttribute('href', v.formats[f.id]);

    const ringEl = heroRing || heroCarousel;
    if (heroRing) {
      const stepDeg = 360 / VOLUMES.length;
      heroRing.style.setProperty('--ring-angle', (-state.ringStep * stepDeg) + 'deg');
    }
    if (ringEl) {
      Array.from(ringEl.children).forEach((slot, i) => {
        const d = (i - state.idx + VOLUMES.length) % VOLUMES.length;
        const pos = d === 0 ? 0 : d === 1 ? 1 : d === VOLUMES.length - 1 ? -1 : 2;
        slot.dataset.pos = String(pos);
        slot.setAttribute('tabindex', pos === 2 ? '-1' : '0');
      });
    }

    document.querySelectorAll('#hero-dock-grid [data-pick]').forEach((btn) => {
      btn.setAttribute('aria-pressed', Number(btn.dataset.pick) === state.idx ? 'true' : 'false');
    });

    document.querySelectorAll('[data-fmt]').forEach((btn) => {
      btn.setAttribute('aria-pressed', btn.dataset.fmt === state.fmt ? 'true' : 'false');
    });

    renderPreview();
  }

  function selectVolume(newIdx, preferredBtn) {
    const n = VOLUMES.length;
    const target = ((newIdx % n) + n) % n;
    const delta = (target - state.idx + n) % n;
    if (delta === 0) return;
    state.ringStep += delta;
    state.idx = target;
    if (heroRing) heroRing.style.setProperty('--ring-dur', Math.min(920, 420 + delta * 80) + 'ms');
    renderHero();
    scrollActiveDockIntoView(preferredBtn);
    const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    const box = document.querySelector('.hero-title-box');
    if (box && !reduce) {
      box.classList.remove('is-switching');
      void box.offsetWidth;
      box.classList.add('is-switching');
    }
  }

  function measureDockLoop() {
    if (!dockGrid || !dockLoop.firstMid || !dockLoop.firstNext) return 0;
    dockLoop.setWidth = dockLoop.firstNext.offsetLeft - dockLoop.firstMid.offsetLeft;
    return dockLoop.setWidth;
  }

  function setDockScrollInstant(left) {
    if (!dockGrid) return;
    const prevBehavior = dockGrid.style.scrollBehavior;
    const prevSnap = dockGrid.style.scrollSnapType;
    dockGrid.style.scrollBehavior = 'auto';
    dockGrid.style.scrollSnapType = 'none';
    dockGrid.scrollLeft = left;
    void dockGrid.offsetLeft;
    dockGrid.style.scrollBehavior = prevBehavior;
    dockGrid.style.scrollSnapType = prevSnap;
  }

  function recenterDockSilently() {
    if (!dockGrid || dockLoop.setWidth <= dockGrid.clientWidth + 2) return;
    const sw = dockLoop.setWidth;
    if (dockGrid.scrollLeft < sw * 0.5) setDockScrollInstant(dockGrid.scrollLeft + sw);
    else if (dockGrid.scrollLeft >= sw * 1.5) setDockScrollInstant(dockGrid.scrollLeft - sw);
  }

  function updateDockNav() {
    if (!dockGrid || !dockPrev || !dockNext) return;
    const canLoop = dockLoop.setWidth > dockGrid.clientWidth + 2;
    dockPrev.hidden = !canLoop;
    dockNext.hidden = !canLoop;
  }

  function refreshDockLoop(initial) {
    if (!dockGrid) return;
    const oldSw = dockLoop.setWidth;
    const sw = measureDockLoop();
    if (sw > dockGrid.clientWidth + 2) {
      if (initial || oldSw === 0) setDockScrollInstant(sw);
      else if (Math.abs(sw - oldSw) > 1) {
        const rel = ((dockGrid.scrollLeft % oldSw) + oldSw) % oldSw;
        setDockScrollInstant(sw + (rel / oldSw) * sw);
      } else {
        recenterDockSilently();
      }
    }
    updateDockNav();
  }

  function scrollActiveDockIntoView(preferredBtn) {
    if (!dockGrid) return;
    const sw = dockLoop.setWidth || measureDockLoop();
    if (sw <= dockGrid.clientWidth + 2) return;
    let activeBtn = preferredBtn || null;
    if (!activeBtn || !dockGrid.contains(activeBtn)) {
      const viewCenter = dockGrid.scrollLeft + dockGrid.clientWidth / 2;
      const candidates = dockGrid.querySelectorAll('[data-pick="' + state.idx + '"]');
      let bestDist = Infinity;
      candidates.forEach((btn) => {
        const center = btn.offsetLeft + btn.offsetWidth / 2;
        const dist = Math.abs(center - viewCenter);
        if (dist < bestDist) { bestDist = dist; activeBtn = btn; }
      });
    }
    if (!activeBtn) return;
    const targetLeft = activeBtn.offsetLeft - (dockGrid.clientWidth - activeBtn.offsetWidth) / 2;
    const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    dockGrid.scrollTo({ left: Math.max(0, targetLeft), behavior: reduce ? 'auto' : 'smooth' });
  }

  function updateReadingProgress(scroller) {
    if (!dlgProgress || !dlgProgressBar || state.dlgTab !== 'read') return;
    const el = scroller || document.getElementById('rd-pane');
    if (!el) return;
    const max = el.scrollHeight - el.clientHeight;
    const pct = max > 0 ? Math.min(100, Math.max(0, (el.scrollTop / max) * 100)) : 0;
    dlgProgressBar.style.width = pct.toFixed(1) + '%';
  }

  function updateDialogHeader(v) {
    document.getElementById('dlg-title').textContent = v.title;
    document.getElementById('dlg-tab-toc').setAttribute('aria-pressed', state.dlgTab === 'toc' ? 'true' : 'false');
    document.getElementById('dlg-tab-read').setAttribute('aria-pressed', state.dlgTab === 'read' ? 'true' : 'false');
    dialog.classList.toggle('is-reading', state.dlgTab === 'read');
    if (state.dlgTab === 'read') dialog.setAttribute('data-reader-surface', state.reader.surface);
    else dialog.removeAttribute('data-reader-surface');
    if (dlgProgress) dlgProgress.classList.toggle('is-active', state.dlgTab === 'read');
    if (dlgProgressBar && state.dlgTab !== 'read') dlgProgressBar.style.width = '0%';
  }

  function renderDialogToc(v) {
    const linksHtml = FORMATS.map((fmt) =>
      '<a class="toc-dl-link ui-focus" href="' + v.formats[fmt.id] + '">' +
        '<span>' + escapeHtml(fmt.label) + '</span>' +
        '<span class="toc-dl-action"><span>' + escapeHtml(fmt.action) + '</span><svg class="icon" aria-hidden="true"><use href="#icon-' + (fmt.id === 'md' ? 'external' : 'download') + '"></use></svg></span>' +
      '</a>'
    ).join('');

    const chaptersHtml = v.toc.map((title, idx) =>
      '<li><button type="button" class="toc-chapter-btn ui-focus" data-jump-idx="' + idx + '">' +
        escapeHtml(title) +
      '</button></li>'
    ).join('');

    dlgContent.innerHTML =
      '<div class="toc-grid" data-vol="' + v.id + '">' +
        '<div class="toc-side">' +
          '<div class="a4-thumb a4-thumb--lg">' +
            '<span class="a4-thumb-kicker">Progetto Inclusione</span>' +
            '<span class="a4-thumb-title">' + escapeHtml(v.title) + '</span>' +
            '<img src="' + v.cover + '" alt="Copertina ' + escapeHtml(v.title) + '" width="1024" height="1024">' +
          '</div>' +
          '<div class="toc-dl-list">' + linksHtml + '</div>' +
        '</div>' +
        '<div class="toc-main">' +
          '<p class="toc-desc">' + escapeHtml(v.desc) + '</p>' +
          '<div class="toc-list-wrap">' +
            '<h3 class="toc-heading">Capitoli della guida</h3>' +
            '<ol class="toc-list">' + chaptersHtml + '</ol>' +
          '</div>' +
        '</div>' +
      '</div>';

    dlgContent.querySelectorAll('[data-jump-idx]').forEach((btn) => {
      btn.addEventListener('click', () => {
        state.dlgScrollHeading = Number(btn.dataset.jumpIdx);
        state.dlgTab = 'read';
        renderDialog();
      });
    });
  }

  function applyReaderVisuals(appEl, paneEl) {
    if (!appEl) return;
    appEl.setAttribute('data-surface', state.reader.surface);
    if (dialog && state.dlgTab === 'read') dialog.setAttribute('data-reader-surface', state.reader.surface);
    appEl.setAttribute('data-font', state.reader.font);
    appEl.setAttribute('data-wide', state.reader.wide ? 'true' : 'false');
    appEl.style.setProperty('--rd-size', state.reader.size + 'px');
    const sizeVal = document.getElementById('rd-size-val');
    if (sizeVal) sizeVal.textContent = state.reader.size + 'px';
    appEl.querySelectorAll('[data-set-font]').forEach((b) => {
      b.setAttribute('aria-pressed', b.dataset.setFont === state.reader.font ? 'true' : 'false');
    });
    appEl.querySelectorAll('[data-set-surface]').forEach((b) => {
      b.setAttribute('aria-pressed', b.dataset.setSurface === state.reader.surface ? 'true' : 'false');
    });
    const wideBtn = document.getElementById('rd-wide');
    if (wideBtn) wideBtn.setAttribute('aria-pressed', state.reader.wide ? 'true' : 'false');
    if (paneEl) updateReadingProgress(paneEl);
  }

  function setActiveTocHeading(appEl, jumpEl, hid) {
    if (!appEl) return;
    appEl.querySelectorAll('.reader-toc-btn').forEach((b) => {
      b.classList.toggle('is-active', b.dataset.tocId === hid);
    });
    if (jumpEl && jumpEl.value !== hid) jumpEl.value = hid;
  }

  function renderParsedReader(v, parsed) {
    if (tocObserver) { tocObserver.disconnect(); tocObserver = null; }
    const opts = parsed.headings.map((h) => '<option value="' + h.id + '">' + escapeHtml(h.title) + '</option>').join('');
    const sideItems = parsed.headings.map((h, i) =>
      '<li><button type="button" class="reader-toc-btn ui-focus' + (i === 0 ? ' is-active' : '') + '" data-toc-id="' + h.id + '">' +
        escapeHtml(h.title) +
      '</button></li>'
    ).join('');

    dlgContent.innerHTML =
      '<div id="rd-app" class="reader-app" data-surface="' + state.reader.surface + '" data-font="' + state.reader.font + '" data-wide="' + (state.reader.wide ? 'true' : 'false') + '" style="--rd-size:' + state.reader.size + 'px;">' +
        '<div class="reader-toolbar">' +
          '<select id="rd-jump" class="reader-select ui-focus" aria-label="Vai a un capitolo">' + opts + '</select>' +
          '<div class="reader-controls">' +
            '<div class="reader-ctrl-seg" role="group" aria-label="Dimensione del testo">' +
              '<button type="button" id="rd-dec" class="reader-size-btn ui-focus" aria-label="Riduci dimensione testo">A−</button>' +
              '<span id="rd-size-val" class="reader-size-val" aria-live="polite">' + state.reader.size + 'px</span>' +
              '<button type="button" id="rd-inc" class="reader-size-btn ui-focus" aria-label="Aumenta dimensione testo">A+</button>' +
            '</div>' +
            '<div class="reader-ctrl-seg" role="group" aria-label="Carattere di lettura">' +
              '<button type="button" class="reader-seg-btn ui-focus" data-set-font="sans" aria-pressed="' + (state.reader.font === 'sans') + '">Lineare</button>' +
              '<button type="button" class="reader-seg-btn ui-focus" data-set-font="serif" aria-pressed="' + (state.reader.font === 'serif') + '">Libro</button>' +
            '</div>' +
            '<div class="reader-swatches" role="group" aria-label="Sfondo di lettura">' +
              '<button type="button" class="reader-swatch ui-focus" data-set-surface="white" aria-pressed="' + (state.reader.surface === 'white') + '">Bianco</button>' +
              '<button type="button" class="reader-swatch ui-focus" data-set-surface="cream" aria-pressed="' + (state.reader.surface === 'cream') + '">Crema</button>' +
              '<button type="button" class="reader-swatch ui-focus" data-set-surface="dark" aria-pressed="' + (state.reader.surface === 'dark') + '">Scuro</button>' +
            '</div>' +
            '<button type="button" id="rd-wide" class="reader-toggle-btn ui-focus" aria-pressed="' + (state.reader.wide ? 'true' : 'false') + '"><svg class="icon" aria-hidden="true"><use href="#icon-line-height"></use></svg><span>Spaziatura ampia</span></button>' +
          '</div>' +
        '</div>' +
        '<div class="reader-layout">' +
          '<aside class="reader-toc" aria-label="Capitoli della guida">' +
            '<p class="reader-toc-label">In questa guida</p>' +
            '<ul class="reader-toc-list">' + sideItems + '</ul>' +
          '</aside>' +
          '<div id="rd-pane" class="reader-pane">' +
            '<article id="rd-body" class="reader-content">' + parsed.html + '</article>' +
          '</div>' +
        '</div>' +
      '</div>';

    const appEl = document.getElementById('rd-app');
    const paneEl = document.getElementById('rd-pane');
    const bodyEl = document.getElementById('rd-body');
    const jumpEl = document.getElementById('rd-jump');

    document.getElementById('rd-dec').addEventListener('click', () => { state.reader.size = Math.max(15, state.reader.size - 1); saveReaderPrefs(); applyReaderVisuals(appEl, paneEl); });
    document.getElementById('rd-inc').addEventListener('click', () => { state.reader.size = Math.min(24, state.reader.size + 1); saveReaderPrefs(); applyReaderVisuals(appEl, paneEl); });
    appEl.querySelectorAll('[data-set-font]').forEach((btn) => btn.addEventListener('click', () => { state.reader.font = btn.dataset.setFont; saveReaderPrefs(); applyReaderVisuals(appEl, paneEl); }));
    appEl.querySelectorAll('[data-set-surface]').forEach((btn) => btn.addEventListener('click', () => { state.reader.surface = btn.dataset.setSurface; saveReaderPrefs(); applyReaderVisuals(appEl, paneEl); }));
    document.getElementById('rd-wide').addEventListener('click', () => { state.reader.wide = !state.reader.wide; saveReaderPrefs(); applyReaderVisuals(appEl, paneEl); });

    const scrollToHeading = (hid, smooth) => {
      const target = bodyEl.querySelector('#' + hid);
      if (target) {
        target.scrollIntoView({ behavior: smooth ? 'smooth' : 'auto', block: 'start' });
        setActiveTocHeading(appEl, jumpEl, hid);
      }
    };
    jumpEl.addEventListener('change', () => scrollToHeading(jumpEl.value, true));
    appEl.querySelectorAll('.reader-toc-btn').forEach((btn) => btn.addEventListener('click', () => scrollToHeading(btn.dataset.tocId, true)));
    paneEl.addEventListener('scroll', () => updateReadingProgress(paneEl), { passive: true });

    if ('IntersectionObserver' in window) {
      tocObserver = new IntersectionObserver((entries) => {
        const visible = entries.filter((e) => e.isIntersecting);
        if (visible.length) setActiveTocHeading(appEl, jumpEl, visible[0].target.id);
      }, { root: paneEl, rootMargin: '0px 0px -75% 0px', threshold: 0 });
      bodyEl.querySelectorAll('h2[id]').forEach((h) => tocObserver.observe(h));
    }

    if (state.dlgScrollHeading !== null) {
      const idx = state.dlgScrollHeading;
      state.dlgScrollHeading = null;
      const h = parsed.headings[idx];
      if (h) scrollToHeading(h.id, false);
    }
    updateReadingProgress(paneEl);
  }

  function renderDialogRead(v) {
    if (!hasSavedReaderPrefs()) {
      state.reader = defaultReaderFromTheme(state.theme);
      if (dialog) dialog.setAttribute('data-reader-surface', state.reader.surface);
    }
    if (mdCache.has(v.id)) { renderParsedReader(v, mdCache.get(v.id)); return; }

    dlgContent.innerHTML =
      '<div class="reader-app" data-surface="' + state.reader.surface + '">' +
        '<div class="reader-status"><p style="margin:0;">Caricamento del testo integrale…</p></div>' +
      '</div>';

    fetch(v.formats.md)
      .then((res) => { if (!res.ok) throw new Error('HTTP ' + res.status); return res.text(); })
      .then((text) => {
        const parsed = parseGuideMarkdown(text);
        mdCache.set(v.id, parsed);
        if (dialog.open && state.dlgTab === 'read' && VOLUMES[state.dlgIdx].id === v.id) renderParsedReader(v, parsed);
      })
      .catch(() => {
        if (!dialog.open || state.dlgTab !== 'read' || VOLUMES[state.dlgIdx].id !== v.id) return;
        dlgContent.innerHTML =
          '<div class="reader-app" data-surface="' + state.reader.surface + '">' +
            '<div class="reader-status">' +
              '<p style="margin:0;">Non è stato possibile caricare la lettura integrale in questa finestra. Puoi aprire direttamente il file di testo o scaricare la versione PDF.</p>' +
              '<div class="hero-actions">' +
                '<a class="btn-primary ui-focus" href="' + v.formats.md + '">Apri la versione testo</a>' +
                '<a class="btn-secondary ui-focus" href="' + v.formats.color + '">Scarica PDF a colori</a>' +
              '</div>' +
            '</div>' +
          '</div>';
      });
  }

  function renderDialog() {
    const v = VOLUMES[state.dlgIdx];
    updateDialogHeader(v);
    dlgContent.scrollTop = 0;
    if (state.dlgTab === 'toc') renderDialogToc(v);
    else renderDialogRead(v);
  }

  function openDialog(idx, tab) {
    state.dlgIdx = idx;
    state.dlgTab = tab;
    state.dlgScrollHeading = null;
    renderDialog();
    if (!dialog.open) dialog.showModal();
  }

  // Eventi hero, carosello e swipe
  document.getElementById('prev-vol').addEventListener('click', () => selectVolume(state.idx - 1));
  document.getElementById('next-vol').addEventListener('click', () => selectVolume(state.idx + 1));

  if (heroRing) {
    heroRing.addEventListener('transitionend', (e) => {
      if (e.target !== heroRing || e.propertyName !== 'transform') return;
      if (state.ringStep >= VOLUMES.length) {
        state.ringStep = state.ringStep % VOLUMES.length;
        const stepDeg = 360 / VOLUMES.length;
        heroRing.style.transition = 'none';
        heroRing.style.setProperty('--ring-angle', (-state.ringStep * stepDeg) + 'deg');
        void heroRing.offsetWidth;
        heroRing.style.transition = '';
      }
    });
  }

  document.querySelectorAll('[data-pick]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const target = Number(btn.dataset.pick);
      if (target === state.idx && btn.classList.contains('c-slot')) openDialog(state.idx, 'toc');
      else selectVolume(target, btn.classList.contains('dock-btn') ? btn : undefined);
    });
  });

  if (heroCarousel) {
    let sx = null, sy = null;
    heroCarousel.addEventListener('pointerdown', (e) => { sx = e.clientX; sy = e.clientY; });
    heroCarousel.addEventListener('pointerup', (e) => {
      if (sx === null) return;
      const dx = e.clientX - sx, dy = e.clientY - sy;
      sx = null; sy = null;
      if (Math.abs(dx) >= 40 && Math.abs(dx) > Math.abs(dy)) selectVolume(state.idx + (dx < 0 ? 1 : -1));
    });
  }

  if (dockGrid) {
    dockGrid.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowRight') {
        e.preventDefault(); selectVolume(state.idx + 1);
        const nb = dockOriginals[state.idx];
        if (nb) nb.focus({ preventScroll: true });
      } else if (e.key === 'ArrowLeft') {
        e.preventDefault(); selectVolume(state.idx - 1);
        const pb = dockOriginals[state.idx];
        if (pb) pb.focus({ preventScroll: true });
      }
    });
    dockGrid.addEventListener('scroll', () => {
      const sw = dockLoop.setWidth;
      if (sw > dockGrid.clientWidth + 2) {
        if (dockGrid.scrollLeft < 24 || dockGrid.scrollLeft > sw * 2 - dockGrid.clientWidth - 24) {
          recenterDockSilently();
        }
        clearTimeout(dockLoop.timer);
        dockLoop.timer = setTimeout(recenterDockSilently, 140);
      }
      updateDockNav();
    }, { passive: true });
    if ('onscrollend' in window) {
      dockGrid.addEventListener('scrollend', () => {
        clearTimeout(dockLoop.timer);
        recenterDockSilently();
      }, { passive: true });
    }
    window.addEventListener('resize', () => refreshDockLoop(false), { passive: true });
    const scrollDockBy = (dir) => {
      recenterDockSilently();
      const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      const step = Math.max(220, Math.round(dockGrid.clientWidth * 0.65));
      dockGrid.scrollBy({ left: dir * step, behavior: reduce ? 'auto' : 'smooth' });
    };
    if (dockPrev) dockPrev.addEventListener('click', () => scrollDockBy(-1));
    if (dockNext) dockNext.addEventListener('click', () => scrollDockBy(1));
  }

  document.querySelectorAll('[data-fmt]').forEach((btn) => {
    btn.addEventListener('click', () => { state.fmt = btn.dataset.fmt; state.previewFmt = btn.dataset.fmt; renderHero(); });
  });
  document.querySelectorAll('[data-preview-fmt]').forEach((btn) => {
    btn.addEventListener('click', () => { state.previewFmt = btn.dataset.previewFmt; state.fmt = btn.dataset.previewFmt; renderHero(); });
  });

  document.getElementById('hero-toc').addEventListener('click', () => openDialog(state.idx, 'toc'));
  document.getElementById('hero-read').addEventListener('click', () => openDialog(state.idx, 'read'));

  document.querySelectorAll('[data-card-toc]').forEach((el) => el.addEventListener('click', (e) => { e.preventDefault(); openDialog(Number(el.dataset.cardToc), 'toc'); }));
  document.querySelectorAll('[data-card-read]').forEach((el) => el.addEventListener('click', (e) => { e.preventDefault(); openDialog(Number(el.dataset.cardRead), 'read'); }));

  document.getElementById('dlg-tab-toc').addEventListener('click', () => { state.dlgTab = 'toc'; renderDialog(); });
  document.getElementById('dlg-tab-read').addEventListener('click', () => { state.dlgTab = 'read'; state.dlgScrollHeading = null; renderDialog(); });

  // Popover Aspetto
  const hasPopover = 'popover' in HTMLElement.prototype;
  if (hasPopover && themePop) {
    themePop.addEventListener('toggle', (e) => {
      if (themeTrigger) themeTrigger.setAttribute('aria-expanded', e.newState === 'open' ? 'true' : 'false');
    });
  } else if (themeTrigger && themePop) {
    themeTrigger.addEventListener('click', () => {
      const open = themePop.classList.toggle('is-open');
      themeTrigger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.addEventListener('click', (e) => {
      if (!themePop.contains(e.target) && !themeTrigger.contains(e.target)) {
        themePop.classList.remove('is-open');
        themeTrigger.setAttribute('aria-expanded', 'false');
      }
    });
  }

  document.querySelectorAll('.theme-opt').forEach((btn) => {
    btn.addEventListener('click', () => {
      const nextTheme = btn.dataset.setTheme;
      if (hasPopover && themePop && themePop.hidePopover) { try { themePop.hidePopover(); } catch (e) {} }
      else if (themePop) {
        themePop.classList.remove('is-open');
        if (themeTrigger) themeTrigger.setAttribute('aria-expanded', 'false');
      }
      applyTheme(nextTheme, true);
    });
  });

  window.addEventListener('storage', (e) => {
    if (e.key === STORAGE_KEY) applyTheme(readSavedTheme(), false);
  });

  if (dialog && !('closedBy' in HTMLDialogElement.prototype)) {
    const outside = (e, d) => {
      const r = d.getBoundingClientRect();
      return e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
    };
    let pressed = false;
    dialog.addEventListener('pointerdown', (e) => { pressed = outside(e, dialog); });
    dialog.addEventListener('pointerup', (e) => { if (pressed && outside(e, dialog)) dialog.close(); });
  }

  // Parametri opzionali (?vol=0..N-1 e ?leggi=fasi|neuro|disabilita|genere|confini|culture)
  const params = new URLSearchParams(window.location.search);
  const vq = params.get('vol');
  if (vq !== null && /^\d+$/.test(vq)) {
    const vi = Number(vq);
    if (vi >= 0 && vi < VOLUMES.length) state.idx = vi;
  }

  applyTheme(state.theme, false);
  renderHero();
  refreshDockLoop(true);
  requestAnimationFrame(() => refreshDockLoop(true));
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => refreshDockLoop(false));

  const leggiParam = params.get('leggi');
  if (leggiParam) {
    const foundIdx = VOLUMES.findIndex((v) => v.id === leggiParam);
    if (foundIdx >= 0) {
      state.idx = foundIdx;
      renderHero();
      openDialog(foundIdx, 'read');
    }
  }
})();
