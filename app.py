# app.py
import streamlit as st

# Importe la fonction d'optimisation depuis le fichier optimization_logic.py
from optimization_logic import run_linear_optimization

user_email = ''

if not st.user.is_logged_in:
    st.write("Veuillez vous connecter avec Google.")
    st.login()
else:
    user_email = st.user.email
    if not user_email.endswith('@konbini.com'):
        st.error("Accès réservé aux utilisateurs de Konbini.")
        st.logout()
    elif not user_email:
        st.error("Error.")
        st.logout()
    else:
        st.write(f"Bienvenue {st.user.name}")
        if st.button('Log out'):
            st.logout()

        # --- Configuration de la page Streamlit ---
        st.set_page_config(
            page_title="Outil d'Optimisation Linéaire",
            layout="centered",  # Choisir 'centered' ou 'wide' pour la mise en page
            initial_sidebar_state="expanded"  # État initial de la barre latérale
        )

        # --- Titre et description de l'application ---
        st.title("✨ Outil d'Optimisation Linéaire Simple")
        st.write("Entrez les paramètres de votre problème de programmation linéaire pour trouver la solution optimale.")

        # --- Section des Inputs pour la fonction objectif ---
        st.header("Objectif : Minimiser la dépense publicitaire totale sous la contrainte 1 et la contrainte 2")
        st.write("Cette fonction cherche à minimiser la dépense totale représentée par $c_x x + c_y y$.")
        st.write("$c_x$ = CPM constaté pour l'ensemble de publicité dont l'objectif de performance est de maximiser les clics")
        st.write("$c_y$ = CPM constaté pour l'ensemble de publicité dont l'objectif de performance est de maximiser les impressions")
        st.write("$x$ = nombre d'impressions à effectuer pour l'ensemble de publicité dont l'objectif de performance est de maximiser les clics")
        st.write("$y$ = nombre d'impressions à effectuer pour l'ensemble de publicité dont l'objectif de performance est de maximiser les impressions")
        st.write("Chaque coût est calculé en multipliant le **CPM (Coût Pour Mille)** de la campagne par le **nombre total d'impressions générées** (puis divisé par 1000).")

        # --- Section des Inputs pour les contraintes Ax <= b ---

        st.markdown("---")  # Ligne de séparation pour la lisibilité

        # Contrainte 1 : a_row1_col1 * x + a_row1_col2 * y <= b_val1
        st.subheader("Contrainte 1:")
        # ---st.subheader("Contrainte 1 : $A_{11} x + A_{12} y \le b_1$")---
        col_a11, col_a12, col_b1 = st.columns(3)
        # ---with col_a11:---
        a_row1_col1 = -1.0
        # ---a_row1_col1 = st.number_input(
        # "Coefficient $A_{11}$", value=-1.0, format="%.4f", key="a11_c1", help="Coefficient de x dans la contrainte 1.")---
        # ---with col_a12:------
        a_row1_col2 = -1.0
        # ---a_row1_col2 = st.number_input(
        # "Coefficient $A_{12}$", value=-1.0, format="%.4f", key="a12_c1", help="Coefficient de y dans la contrainte 1.")---
        # ---with col_b1:---
        b_val1 = st.number_input("Nombre minimum d'impressions à effectuer", value=1111111,
                                key="b1_c1", help="Valeur de la limite de la contrainte 1.")

        st.markdown("---")  # Ligne de séparation pour la lisibilité

        # Contrainte 2 : a_row2_col1 * x + a_row2_col2 * y <= b_val2
        # st.subheader("Contrainte 2 : $A_{21} x + A_{22} y \le b_2$")
        st.subheader("Contrainte 2 : ")
        b_val2 = st.number_input("Nombre minimum de clics à effectuer", value=8000,
                                key="b2_c2", help="Valeur de la limite de la contrainte 2.")

        st.markdown("---")  # Ligne de séparation pour la lisibilité

        st.subheader("Indiquer les CPMs constatés")
        col_cx, col_cy = st.columns(2)
        with col_cx:
            c_val_x = st.number_input(
                "CPM ($c_x$) - maximisation des clics",  # Libellé mis à jour
                value=4.07,
                format="%.2f",
                help="CPM (Coût Pour Mille) pour la campagne X (objectif de clics). La variable 'x' représente le **nombre total d'unités d'impressions** générées. Le coût unitaire réel utilisé par le solveur est donc ce CPM divisé par 1000."
            )
        with col_cy:
            c_val_y = st.number_input(
                "CPM ($c_y$) - maximisation des impressions",  # Libellé mis à jour
                value=0.64,
                format="%.2f",
                help="CPM (Coût Pour Mille) pour la campagne Y (objectif d'impressions). La variable 'y' représente le **nombre total d'impressions générés. Le coût unitaire réel utilisé par le solveur est donc ce CPM divisé par 1000."
            )
        st.markdown("---")
        st.subheader("Indiquer les CTRs constatés")
        col_a21, col_a22 = st.columns(2)
        with col_a21:
            # a_row2_col1 = st.number_input(
            # "CTR (objectif de clics)", value=0.0110, format="%.4f", key="a21_c2", help="Coefficient de x dans la contrainte 2.")
            a_row2_col1_percent = st.number_input(
                "CTR (%) - maximisation des clics", value=1.1, format="%.2f", key="a21_c2", help="Coefficient de x dans la contrainte 2, en pourcentage.")
            # Et ensuite, avant d'appeler run_linear_optimization:
        a_row2_col1 = a_row2_col1_percent / 100.0  # Convertir en décimal
        with col_a22:
            # a_row2_col2 = st.number_input(
            # "CTR (objectif d'impressions)", value=0.0007, format="%.4f", key="a22_c2", help="Coefficient de y dans la contrainte 2.")

            a_row2_col2_percent = st.number_input("CTR (%) - maximisation des impressions", value=0.07, format="%.2f", key="a22_c2",
                                                help="Coefficient de y dans la contrainte 2, en pourcentage. Représente l'impact de y sur le CTR/VTR combiné.")
            # Conversion du pourcentage en décimal
            a_row2_col2 = a_row2_col2_percent / 100.0


        st.write("---")  # Ligne de séparation

        # --- Bouton pour lancer l'optimisation ---
        if st.button("Lancer l'Optimisation", type="primary"):
            st.info("Calcul en cours... ⏳")

            # Appelle la fonction d'optimisation avec les valeurs des inputs
            resultats_optimisation = run_linear_optimization(
                c_val_x, c_val_y,
                a_row1_col1, a_row1_col2, -b_val1,
                -a_row2_col1, -a_row2_col2, -b_val2
            )

            st.write("---")
            st.header("Résultats de l'Optimisation")

            # Affiche les résultats en fonction du succès de l'optimisation
            if resultats_optimisation["success"]:
                st.success("Solution optimale trouvée !")
                st.write(
                    f"**Variable x (nombre total d'impressions avec maximisation des clics) :** {resultats_optimisation['x'][0]:,.2f}")
                st.write(
                    f"**Variable y (nombre total d'impressions avec maximisation des impressions) :** {resultats_optimisation['x'][1]:,.2f}")

                # Division par 1000 pour afficher le coût réel en euros, comme votre code original
                cout_minimal_reel = resultats_optimisation['fun'] / 1000
                st.metric(label="Valeur Minimale du Coût",
                        value=f"{cout_minimal_reel:,.2f} €")
                st.balloons()  # Petite animation pour le succès

            else:
                st.error("Pas de solution optimale trouvée.")
                st.write(
                    f"**Message du solveur :** {resultats_optimisation['message']}")
                st.warning("Veuillez vérifier vos contraintes. Il est possible que le problème soit infaisable (pas de solution qui respecte toutes les contraintes) ou illimité (la fonction objectif peut être minimisée indéfiniment).")

        # --- Section d'information dans la barre latérale ---
        st.sidebar.header("À Propos")
        st.sidebar.info(
            "Cet outil interactif vous permet d'ajuster les coefficients "
            "de la fonction objectif et des contraintes pour un problème "
            "simple de programmation linéaire et d'en visualiser la solution."
        )
        st.sidebar.markdown("---")
        st.sidebar.write("Développé par Laurence ❤️ et Streamlit.")