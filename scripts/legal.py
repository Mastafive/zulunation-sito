"""Testi di Informativa privacy e Cookie policy, generati con i dati di site.json -> "legal"."""
import html

E = html.escape


def _titolare(L):
    parts = [f"<strong>{E(L['titolare'])}</strong>"]
    if L.get("indirizzo"):
        parts.append(E(L["indirizzo"]))
    if L.get("codice_fiscale"):
        parts.append("C.F. " + E(L["codice_fiscale"]))
    contatti = f'email <a href="mailto:{E(L["email"])}">{E(L["email"])}</a>'
    if L.get("pec"):
        contatti += f' · PEC <a href="mailto:{E(L["pec"])}">{E(L["pec"])}</a>'
    return ", ".join(parts) + ". Contatti: " + contatti + "."


def privacy_html(L, U):
    benef = E(L.get("beneficiario_donazioni") or L["titolare"])
    return f"""
<p class="legal-meta">Ultimo aggiornamento: {E(L["ultimo_aggiornamento"])}</p>
<p>Questa pagina spiega quali dati personali tratta questo sito, perché e quali diritti hai, ai sensi del Regolamento UE 2016/679 (GDPR) e del D.Lgs. 196/2003.</p>

<h2>1. Titolare del trattamento</h2>
<p>{_titolare(L)}</p>

<h2>2. Dati di navigazione</h2>
<p>Il sito è statico ed è ospitato su GitHub Pages (GitHub, Inc.). Come ogni server web, quello del fornitore registra per motivi tecnici e di sicurezza alcuni dati di ogni richiesta: indirizzo IP, data e ora, pagina richiesta, tipo di browser. Non usiamo questi dati per identificarti o profilarti.</p>
<p>Il sito <strong>non usa strumenti di statistica, pubblicità o profilazione</strong>. Caratteri tipografici e immagini sono serviti direttamente dal sito, senza richieste a servizi esterni.</p>

<h2>3. Email che ci invii</h2>
<p>Se ci scrivi agli indirizzi pubblicati nel sito (per informazioni, per diventare membro, per eventi e collaborazioni), trattiamo il tuo nome, il tuo indirizzo email e quello che scrivi, solo per risponderti e gestire la tua richiesta. Per la posta usiamo Gmail (Google).</p>

<h2>4. Donazioni</h2>
<p>Il tasto “Dona qui” apre il sito di PayPal. Il pagamento avviene interamente su PayPal, che tratta i tuoi dati come titolare autonomo secondo la propria <a href="https://www.paypal.com/it/legalhub/privacy-full" target="_blank" rel="noopener">informativa privacy</a>. Il beneficiario della donazione, {benef}, riceve da PayPal i dati della transazione (nome, email, importo, data) e li usa per gestire la donazione e per gli obblighi amministrativi e contabili.</p>

<h2>5. Contenuti esterni e link</h2>
<p>Alcuni articoli contengono video di YouTube, Vimeo e altre piattaforme. Questi contenuti vengono caricati solo se dai il consenso: i dettagli sono nella <a href="{U("/cookie-policy/")}">Cookie policy</a>. Quando apri un link verso altri siti o social network (per esempio Instagram) valgono le informative di quei siti.</p>

<h2>6. Perché trattiamo i dati (basi giuridiche)</h2>
<ul>
<li>Funzionamento e sicurezza del sito: legittimo interesse (art. 6.1.f GDPR).</li>
<li>Risposta alle email e gestione delle richieste di adesione: esecuzione di una tua richiesta (art. 6.1.b).</li>
<li>Gestione contabile delle donazioni: obbligo di legge (art. 6.1.c).</li>
<li>Caricamento di contenuti esterni: tuo consenso (art. 6.1.a), revocabile in ogni momento.</li>
</ul>

<h2>7. Per quanto tempo</h2>
<ul>
<li>Dati di navigazione: per il tempo stabilito dal fornitore di hosting per i log di sicurezza.</li>
<li>Email: per il tempo necessario a gestire la richiesta; poi vengono cancellate, salvo che servano per un rapporto in corso (per esempio l'adesione).</li>
<li>Dati delle donazioni: 10 anni, come previsto per le scritture contabili.</li>
</ul>

<h2>8. Chi riceve i dati</h2>
<p>I fornitori che ci servono per far funzionare il sito e i contatti: GitHub (hosting), Google (posta elettronica), PayPal (donazioni) e, solo se dai il consenso, i fornitori dei contenuti incorporati (Google per YouTube, Vimeo). Alcuni hanno sede negli Stati Uniti: il trasferimento si basa sull'EU-US Data Privacy Framework o sulle clausole contrattuali standard approvate dalla Commissione europea. Non vendiamo né cediamo i tuoi dati ad altri.</p>

<h2>9. I tuoi diritti</h2>
<p>Puoi chiedere in qualsiasi momento di accedere ai tuoi dati, correggerli, cancellarli, limitarne il trattamento, opporti, riceverli in formato portabile e revocare il consenso dato (artt. 15–22 GDPR), scrivendo a <a href="mailto:{E(L["email"])}">{E(L["email"])}</a>. Se ritieni che il trattamento violi la normativa puoi presentare reclamo al <a href="https://www.garanteprivacy.it" target="_blank" rel="noopener">Garante per la protezione dei dati personali</a>.</p>

<h2>10. Modifiche</h2>
<p>Se cambiamo questa informativa aggiorniamo la data in alto.</p>
"""


def cookie_html(L, U):
    return f"""
<p class="legal-meta">Ultimo aggiornamento: {E(L["ultimo_aggiornamento"])}</p>
<p>Questa pagina descrive gli strumenti che leggono o salvano informazioni sul tuo dispositivo quando visiti il sito, secondo le Linee guida del Garante privacy del 10 giugno 2021.</p>

<h2>Cookie tecnici</h2>
<p>Il sito non imposta cookie propri. Salva nel tuo browser (localStorage) un solo dato tecnico: la scelta che fai nel banner.</p>
<table class="legal-table">
<thead><tr><th>Nome</th><th>Scopo</th><th>Durata</th></tr></thead>
<tbody><tr><td><code>zn-consent</code></td><td>Ricorda se hai accettato o rifiutato i contenuti esterni, così il banner non compare a ogni pagina.</td><td>6 mesi, poi la scelta ti viene richiesta</td></tr></tbody>
</table>
<p>Gli strumenti tecnici non richiedono consenso.</p>

<h2>Cookie analitici e di profilazione</h2>
<p>Il sito non usa statistiche, pixel pubblicitari o cookie di profilazione.</p>

<h2>Contenuti di terze parti (solo con consenso)</h2>
<p>Alcuni articoli contengono video incorporati. Finché non dai il consenso al loro posto vedi un riquadro e il tuo browser non contatta queste piattaforme. Se accetti, la piattaforma può installare i propri cookie, anche di profilazione, secondo la sua informativa.</p>
<table class="legal-table">
<thead><tr><th>Fornitore</th><th>Contenuto</th><th>Informativa</th></tr></thead>
<tbody>
<tr><td>YouTube (Google Ireland Ltd.)</td><td>Video incorporati. Usiamo la versione “privacy avanzata” (youtube-nocookie.com).</td><td><a href="https://policies.google.com/privacy" target="_blank" rel="noopener">policies.google.com/privacy</a></td></tr>
<tr><td>Blogger (Google)</td><td>Video caricati sul vecchio blog</td><td><a href="https://policies.google.com/privacy" target="_blank" rel="noopener">policies.google.com/privacy</a></td></tr>
<tr><td>Vimeo, Inc.</td><td>Video incorporati</td><td><a href="https://vimeo.com/privacy" target="_blank" rel="noopener">vimeo.com/privacy</a></td></tr>
</tbody>
</table>

<h2>Come dare o togliere il consenso</h2>
<ul>
<li>Dal banner, con “Accetta tutti” o “Solo necessari”. Chiudere il banner con la × equivale a “Solo necessari”.</li>
<li>In qualsiasi momento da <button type="button" class="linklike" data-cc-open>Gestisci cookie</button>, anche in fondo a ogni pagina.</li>
<li>Su un singolo video, con “Carica il contenuto”: vale solo per quel video.</li>
<li>Dalle impostazioni del browser puoi cancellare i dati salvati e bloccare i cookie di terze parti.</li>
</ul>

<h2>Link esterni e donazioni</h2>
<p>I link a Instagram, PayPal e ad altri siti non caricano nulla finché non li apri. Una volta aperti valgono le informative di quei siti.</p>

<p>Per tutto il resto vedi l'<a href="{U("/privacy/")}">Informativa privacy</a>. Titolare: {E(L["titolare"])}, <a href="mailto:{E(L["email"])}">{E(L["email"])}</a>.</p>
"""
