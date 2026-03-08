import streamlit as st
import datetime

# --- CONFIGURATION DE LA PAGE ---
st.set_page_config(
    page_title="SmartRadiology - Dr Kabaou Nadim",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CSS PERSONNALISÉ ---
st.markdown("""
    <style>
    .main-header {
        font-size: 2.2rem;
        color: #3B8ED0;
        text-align: center;
        font-weight: bold;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.3rem;
        font-weight: bold;
        color: #3B8ED0;
        border-bottom: 2px solid #3B8ED0;
        margin-top: 20px;
        margin-bottom: 10px;
        padding-bottom: 5px;
    }
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# --- GESTION DE L'ÉTAT (SESSION STATE) ---
if 'nodules' not in st.session_state:
    st.session_state['nodules'] = []
if 'report_text' not in st.session_state:
    st.session_state['report_text'] = ""

# --- FONCTIONS UTILITAIRES ---
def reset_all():
    st.session_state['nodules'] = []
    st.session_state['report_text'] = ""
    st.rerun()

def add_nodule():
    new_id = len(st.session_state['nodules']) + 1
    st.session_state['nodules'].append({
        "id": new_id,
        "loc": "Lobe Droit",
        "site": "Médio-lobaire",
        "L": 0.0, "l": 0.0, "ep": 0.0,
        "type": "Solide",
        "forme": "Ovale",
        "contours": "Réguliers",
        "echo": "Isoéchogène",
        "microcalcif": False
    })

def delete_nodule(index):
    st.session_state['nodules'].pop(index)
    for i, nod in enumerate(st.session_state['nodules']):
        nod['id'] = i + 1
    st.rerun()

# =============================================================================
# SIDEBAR
# =============================================================================
with st.sidebar:
    st.title("SmartRadiology")
    st.markdown("### Dr Kabaou Nadim")
    st.info("Médecin Radiologue")
    
    st.markdown("---")
    if st.button("📄 GÉNÉRER LE CR", type="primary"):
        generate_flag = True
    else:
        generate_flag = False
        
    if st.button("🗑️ Nouvel Examen", type="secondary"):
        reset_all()

# =============================================================================
# INTERFACE PRINCIPALE
# =============================================================================
st.markdown('<div class="main-header">SmartRadiology - Échographie Thyroïde</div>', unsafe_allow_html=True)

# --- 1. GÉNÉRAL & MENSURATIONS ---
col_g1, col_g2 = st.columns([1, 2])

with col_g1:
    st.markdown('<div class="sub-header">Général</div>', unsafe_allow_html=True)
    indication = st.text_input("Indication", value="Bilan thyroïdien.")
    sexe = st.radio("Sexe", ["F", "H"], horizontal=True)
    
    st.markdown('<div class="sub-header">Parenchyme</div>', unsafe_allow_html=True)
    structure = st.radio("Structure", ["Homogène", "Hétérogène"], horizontal=True)
    plongeant = st.checkbox("Goitre Plongeant (Rétro-sternal)")

with col_g2:
    st.markdown('<div class="sub-header">Mensurations (mm)</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    
    with c1:
        st.caption("Lobe Droit")
        ld_L = st.number_input("LD Long", 0.0, 100.0, 0.0, step=1.0)
        ld_l = st.number_input("LD Larg", 0.0, 100.0, 0.0, step=1.0)
        ld_ep = st.number_input("LD Épais", 0.0, 100.0, 0.0, step=1.0)
    
    with c2:
        st.caption("Lobe Gauche")
        lg_L = st.number_input("LG Long", 0.0, 100.0, 0.0, step=1.0)
        lg_l = st.number_input("LG Larg", 0.0, 100.0, 0.0, step=1.0)
        lg_ep = st.number_input("LG Épais", 0.0, 100.0, 0.0, step=1.0)
        
    with c3:
        st.caption("Isthme & Vol")
        isthme_ep = st.number_input("Isthme", 0.0, 50.0, 0.0, step=0.1)
        vld = ld_L * ld_l * ld_ep * 0.479 / 1000
        vlg = lg_L * lg_l * lg_ep * 0.479 / 1000
        vol_tot = vld + vlg
        st.metric("Volume (cc)", f"{vol_tot:.1f}", delta_color="off")

# --- 2. NODULES ---
st.markdown('<div class="sub-header">Nodules</div>', unsafe_allow_html=True)
if st.button("➕ Ajouter un Nodule"):
    add_nodule()

if not st.session_state['nodules']:
    st.caption("Aucun nodule ajouté.")
else:
    for i, nod in enumerate(st.session_state['nodules']):
        with st.expander(f"Nodule N{nod['id']} ({nod['loc']})", expanded=True):
            col_n1, col_n2, col_n3 = st.columns([1, 1, 0.1])
            
            with col_n1:
                nod['loc'] = st.selectbox("Localisation", ["Lobe Droit", "Lobe Gauche", "Isthme"], key=f"loc_{i}", index=["Lobe Droit", "Lobe Gauche", "Isthme"].index(nod['loc']))
                nod['site'] = st.selectbox("Site", ["Supérieur", "Médio-lobaire", "Inférieur", "Médio-isthmique"], key=f"site_{i}", index=["Supérieur", "Médio-lobaire", "Inférieur", "Médio-isthmique"].index(nod['site']))
                
                st.caption("Dimensions (mm)")
                c_dim1, c_dim2, c_dim3 = st.columns(3)
                nod['L'] = c_dim1.number_input("Long", value=nod['L'], key=f"L_{i}", step=1.0)
                nod['l'] = c_dim2.number_input("Larg", value=nod['l'], key=f"l_{i}", step=1.0)
                nod['ep'] = c_dim3.number_input("Épais", value=nod['ep'], key=f"ep_{i}", step=1.0)
                
            with col_n2:
                nod['type'] = st.selectbox("Type", ["Solide", "Mixte", "Kystique", "Spongiforme"], key=f"type_{i}", index=["Solide", "Mixte", "Kystique", "Spongiforme"].index(nod['type']))
                
                if nod['type'] in ["Solide", "Mixte"]:
                    st.markdown("---")
                    c_det1, c_det2 = st.columns(2)
                    with c_det1:
                        st.caption("Morphologie")
                        nod['forme'] = st.radio("Forme", ["Ovale", "Plus haute que large"], key=f"f_{i}", index=["Ovale", "Plus haute que large"].index(nod['forme']))
                        nod['contours'] = st.radio("Contours", ["Réguliers", "Irréguliers"], key=f"c_{i}", index=["Réguliers", "Irréguliers"].index(nod['contours']))
                    with c_det2:
                        st.caption("Échostructure")
                        nod['echo'] = st.radio("Écho", ["Isoéchogène", "Hypoéchogène", "Très Hypo"], key=f"e_{i}", index=["Isoéchogène", "Hypoéchogène", "Très Hypo"].index(nod['echo']))
                        nod['microcalcif'] = st.checkbox("Microcalcifications", value=nod['microcalcif'], key=f"mc_{i}")

            with col_n3:
                if st.button("🗑️", key=f"del_{i}"):
                    delete_nodule(i)

# --- 3. GANGLIONS & SALIVAIRES ---
c_adp, c_sal = st.columns(2)
with c_adp:
    st.markdown('<div class="sub-header">Aires Ganglionnaires</div>', unsafe_allow_html=True)
    status_adp = st.radio("Statut ADP", ["Absence", "Banals", "Suspects/Adénomégalies"], horizontal=True)
    
    adp_data = {}
    if status_adp == "Suspects/Adénomégalies":
        st.info("Détails ADP")
        col_a1, col_a2 = st.columns(2)
        with col_a1:
            adp_data['type'] = st.selectbox("Type", ["Suspects", "Adénomégalies"])
            adp_data['nb'] = st.radio("Nombre", ["Unique", "Multiples"], horizontal=True)
            adp_data['chaine'] = st.selectbox("Chaine", ["IIa", "IIb", "III", "IV", "V", "VI"])
            adp_data['cote'] = st.selectbox("Côté", ["Droit", "Gauche"])
        with col_a2:
            adp_data['arch'] = st.radio("Archi", ["Conservée", "Désorganisée"])
            adp_data['cortex'] = st.checkbox("Cortex Épaissi")
            adp_data['kyste'] = st.checkbox("Nécrose/Kyste")
            adp_data['thylike'] = st.checkbox("Thy-like")
            adp_data['taille'] = st.number_input("Petit axe (mm)", 0, 50, 0)

with c_sal:
    st.markdown('<div class="sub-header">Glandes Salivaires</div>', unsafe_allow_html=True)
    status_sal = st.radio("Statut", ["Normal", "Anomalie"], horizontal=True)
    sal_data = {"het": [], "taille_type": "Tuméfiée", "taille_loc": [], "dilat": None}
    if status_sal == "Anomalie":
        with st.expander("Détails Pathologie Salivaire", expanded=True):
            st.markdown("**1. Hétérogène**")
            cols_h = st.columns(4)
            if cols_h[0].checkbox("P.D", key="spd"): sal_data['het'].append("parotide droite")
            if cols_h[1].checkbox("P.G", key="spg"): sal_data['het'].append("parotide gauche")
            if cols_h[2].checkbox("SM.D", key="smd"): sal_data['het'].append("submandibulaire droite")
            if cols_h[3].checkbox("SM.G", key="smg"): sal_data['het'].append("submandibulaire gauche")
            st.markdown("**2. Taille**")
            sal_data['taille_type'] = st.radio("Type", ["Tuméfiée", "Hypotrophique"], horizontal=True)
            sal_data['taille_loc'] = st.multiselect("Glandes touchées", ["Parotide D", "Parotide G", "Submand D", "Submand G"])
            st.markdown("**3. Dilatation**")
            dilat_loc = st.selectbox("Siège", ["Aucune", "Parotide D", "Parotide G", "Submand D", "Submand G"])
            if dilat_loc != "Aucune":
                d_mm = st.number_input("Canal (mm)", 0.0, 20.0, 0.0)
                is_lith = st.checkbox("Lithiase ?")
                l_mm = st.number_input("Taille Lithiase", 0.0, 20.0, 0.0) if is_lith else 0
                sal_data['dilat'] = {"loc": dilat_loc, "mm": d_mm, "lith": is_lith, "l_mm": l_mm}

# =============================================================================
# GÉNÉRATION DU RAPPORT
# =============================================================================
if generate_flag:
    t = []
    t.append(f"Date : {datetime.date.today().strftime('%d/%m/%Y')}")
    t.append(f"INDICATION : {indication}\n")
    t.append("TECHNIQUE : Échographie thyroïdienne et cervicale haute fréquence.\n")
    t.append("RÉSULTATS :")
    
    # 1. THYROIDE
    seuil = 18.0 if sexe == "F" else 25.0
    desc_vol = "" 
    
    if vol_tot > seuil: desc_vol = ", augmentée de taille (Goitre)"
    if vol_tot < 4.0: desc_vol = ", hypotrophique"
    
    phrase_thyro = f"Glande thyroïde{desc_vol}, d'échostructure {structure.lower()}."
    phrase_thyro = phrase_thyro.replace("thyroïde, d'", "thyroïde d'") 
    t.append(phrase_thyro)

    t.append(f"Lobe droit : {ld_L} x {ld_l} x {ld_ep} mm (Vol: {vld:.1f} cc).")
    t.append(f"Lobe gauche : {lg_L} x {lg_l} x {lg_ep} mm (Vol: {vlg:.1f} cc).")
    t.append(f"Isthme : {isthme_ep} mm.")
    t.append(f"Volume total : {vol_tot:.1f} cc.\n")
    
    # 2. NODULES
    max_tirads = 0
    fna_list = []
    
    if not st.session_state['nodules']:
        t.append("Pas de nodule thyroïdien décelable.")
    else:
        for nod in st.session_state['nodules']:
            score = 2
            # Algorithme TIRADS simplifié
            if nod['type'] in ["Solide", "Mixte"]:
                points = 0
                if nod['echo'] == "Très Hypo": points += 1
                if nod['forme'] == "Plus haute que large": points += 1
                if nod['contours'] == "Irréguliers": points += 1
                if nod['microcalcif']: points += 1
                
                if points > 0: score = 5
                elif nod['echo'] == "Hypoéchogène": score = 4
                else: score = 3
            
            if score > max_tirads: max_tirads = score
            
            # TEXTE NODULE
            base = f"(N{nod['id']}) - Nodule {nod['site'].lower()} {nod['loc'].lower()}"
            
            if nod['type'] in ["Kystique", "Spongiforme"]:
                desc = f"d'aspect {nod['type'].lower()}"
            else:
                f_str = "de forme ovalaire" if nod['forme'] == "Ovale" else "plus haut que large"
                e_str = nod['echo'].lower()
                if e_str == "très hypo": e_str = "très hypoéchogène"
                
                desc = f"{nod['type'].lower()}, {f_str}, {e_str}, contours {nod['contours'].lower()}"
                
                if nod['microcalcif']: desc += ", avec microcalcifications"
            
            dims_str = f"{nod['L']} x {nod['l']}"
            if nod['ep'] > 0: dims_str += f" x {nod['ep']}"
            
            t.append(f"{base} {desc}, mesurant {dims_str} mm. (EU-TIRADS {score})")
            
            # Indication FNA (Grand axe)
            sz = nod['L']
            if (score==5 and sz>10) or (score==4 and sz>15) or (score==3 and sz>20):
                fna_list.append(f"N{nod['id']}")
    
    t.append("")
    
    # 3. GANGLIONS
    if status_adp == "Absence":
        t.append("Aires ganglionnaires cervicales libres.")
    elif status_adp == "Banals":
        t.append("Quelques ganglions réactionnels bilatéraux d'allure banale.")
    else:
        sujet = "Adénomégalie" if adp_data['type'] == "Adénomégalies" else "Ganglion suspect"
        nb_str = "unique" if adp_data['nb'] == "Unique" else "multiple"
        archi = "conservée" if adp_data['arch'] == "Conservée" else "désorganisée"
        
        phrase = f"{sujet} {nb_str} de la chaine {adp_data['chaine']} {adp_data['cote']}, d'architecture {archi}"
        if adp_data['cortex']: phrase += ", à cortex épaissi"
        if adp_data['kyste']: phrase += ", nécrosé(e)"
        if adp_data['thylike']: phrase += ", d'aspect Thy-like"
        if adp_data['taille'] > 0: phrase += f" ({adp_data['taille']} mm petit axe)"
        t.append(phrase + ".")
        
    # 4. SALIVAIRES
    if status_sal == "Normal":
        t.append("Glandes salivaires principales sans anomalie.")
    else:
        phrases_sal = []
        if sal_data['het']:
            phrases_sal.append(f"Hétérogénéité parenchymateuse : {', '.join(sal_data['het'])}.")
        if sal_data['taille_loc']:
            phrases_sal.append(f"Glande(s) {', '.join(sal_data['taille_loc'])} {sal_data['taille_type'].lower()}(s).")
        if sal_data['dilat']:
            d = sal_data['dilat']
            msg = f"Dilatation du canal excréteur de la {d['loc']} ({d['mm']} mm)"
            if d['lith']: msg += f" sur lithiase de {d['l_mm']} mm"
            phrases_sal.append(msg + ".")
        t.append(" ".join(phrases_sal))

    # CONCLUSION
    t.append("\nCONCLUSION :")
    c_list = []
    if vol_tot > seuil:
        g_txt = "Goitre"
        if plongeant: g_txt += " plongeant"
        c_list.append(g_txt)
    if vol_tot < 4.0: c_list.append("Hypotrophie thyroïdienne")

    if structure == "Hétérogène": c_list.append("Aspect de thyroïdite")
    
    # --- LOGIQUE CORRIGÉE : SINGULIER / PLURIEL / LOCALISATION ---
    nb_nodules = len(st.session_state['nodules'])
    
    if nb_nodules == 0:
        c_list.append("Absence de nodule suspect.")
    elif nb_nodules == 1:
        # Cas UNIQUE : On ajoute la localisation
        nod_unique = st.session_state['nodules'][0]
        loc_str = nod_unique['loc'].lower()
        
        # Gestion grammaticale propre
        if "isthme" in loc_str:
            loc_formatted = "isthmique"
        else:
            loc_formatted = f"du {loc_str}"
            
        c_list.append(f"Nodule thyroïdien {loc_formatted} classé EU-TIRADS {max_tirads}.")
    else:
        # Cas MULTIPLES : Pluriel, sans loc précise
        c_list.append(f"Nodules thyroïdiens multiples classés au maximum EU-TIRADS {max_tirads}.")
    
    if fna_list:
        c_list.append(f"-> Indication de Cytoponction (FNA) pour : {', '.join(fna_list)}.")
        
    if status_adp == "Suspects/Adénomégalies":
        c_list.append("Adénopathie(s) cervicale(s) à explorer.")

    t.append("\n- ".join([""] + c_list))

    st.session_state['report_text'] = "\n".join(t)

# --- AFFICHAGE FINAL DU CR ---
if st.session_state['report_text']:
    st.markdown("---")
    st.success("Compte rendu généré avec succès !")
    st.text_area("Copier le résultat :", value=st.session_state['report_text'], height=500)
    
    st.markdown("""
    <div style="text-align:center; color:gray; font-size:0.8em; margin-top:20px;">
    SmartRadiology Web App - Dr Kabaou Nadim
    </div>
    """, unsafe_allow_html=True)