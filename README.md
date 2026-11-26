# SEED Secret-Key Encryption — scénario CyberRangeCZ

Reproduction du SEED Lab **« Secret-Key Encryption Lab »** (Wenliang Du) comme scénario CyberRangeCZ : analyse fréquentielle, chiffrements et modes (ECB/CBC/CFB/OFB), padding, propagation d'erreurs, IV et programmation avec la bibliothèque OpenSSL. Une VM entièrement provisionnée ; des **flags uniques par étudiant** pour les tâches 1 à 4. L'énoncé d'origine est fourni tel quel dans `docs/Crypto_Encryption.pdf`.

## Architecture

```
[ seed ] 10.0.2.6 ─ lab-net 10.0.2.0/24 ─ 10.0.2.1 [ router ] ─ WAN (apt au provisioning)
```

Le TP est un TP « poste unique » : aucune machine attaquante n'est nécessaire (Bob et Eve de la Task 6.3 sont des rôles joués par l'étudiant avec `openssl`).

| VM     | IP       | Image  | Rôle                | Démarré par le provisioning                                                  |
| ------ | -------- | ------ | ------------------- | ---------------------------------------------------------------------------- |
| `seed` | 10.0.2.6 | `seed` | poste de l'étudiant | outils (openssl, gcc, libssl-dev, xxd...), fichiers de chaque tâche dans `~/lab` |

Tout est prêt dès l'allocation : l'étudiant n'a plus qu'à faire les expériences.

## Comptes

| Compte                     | Qui l'utilise                              | Droits |
| -------------------------- | ------------------------------------------ | ------ |
| `ubuntu` (`mgmt_user`)     | la plateforme (Ansible, clé SSH)           | sudo   |
| `seed` / `dees`            | l'étudiant (console *Open GUI* ou SSH), créé par le rôle `user-access` | sudo   |

L'étudiant a besoin de `eog`, `bless` (déjà dans l'image `seed`) et de la ligne de commande. Les clés et IV des tâches sont ceux de l'énoncé (publics par conception) ; seuls les **flags** sont secrets.

## Les niveaux et les flags

| Niveau | Tâche de l'énoncé | Fichier (`/home/seed/lab/…`) | Flag |
| ------ | ----------------- | ---------------------------- | ---- |
| Task 1 | Analyse fréquentielle | `task1/ciphertext.txt` | `flag_freq` — dernière phrase de l'article, chiffrée avec une **clé aléatoire par sandbox** |
| Task 2 | Chiffrements et modes | `task2/secret.bin` | `flag_cipher` — chiffré en `bf-cbc` avec clé/IV de l'énoncé |
| Task 3 | ECB vs CBC | `task3/pic_original.bmp` | `flag_ecb` — écrit dans l'image, lisible **uniquement** après chiffrement ECB |
| Task 4 | Padding | `task4/mystery.enc` | `flag_pad` — dernier bloc, visible uniquement avec `-nopad` (le déchiffrement normal échoue) |
| Questions | Task 4 et Task 5 | — | QCM (padding, propagation d'erreurs ECB/CBC/CFB/OFB) |
| Task 6.2 | Même IV (OFB) | — | statique : `Order: Launch a missile!` (données de l'énoncé) |
| Task 6.3 | IV prévisible | `task6/task6.3.txt` | statique : `Yes` (2 essais max) |
| Questions | Task 6.1 et 6.2 (CFB) | — | QCM |
| Task 7 | Programmation (EVP) | `task7/words.txt`, `info.txt` | statique : `Syracuse` |

Le barème total est de **200 points = 20/20** (note = points ÷ 10) : 160 points pour les niveaux à flag, 40 pour les QCM.

Les tâches 6.2, 6.3 et 7 reprennent les valeurs numériques **imposées par l'énoncé** (chiffrés, clés, IV) : leur réponse est donc la même pour tous. Les flags `flag_*` sont générés par la plateforme (APG, `variables.yml`), et la Task 5 n'a pas de flag : les étudiants la font en autonomie, avec des QCM de prédiction **avant** l'expérience, comme demandé.

## Déployer sur CyberRangeCZ

Même procédure que le TP DNS Rebinding :

1. **Sandboxes > Images** : vérifier que `seed` et `debian-12-x86_64` existent.
2. **Sandboxes > Definition** : *Create*, URL Git de ce dépôt, révision `main`.
3. **Sandboxes > Pool** : *Create* (taille 1 pour tester), puis *Allocate*.
4. **Trainings > Definition** : *Upload* de `training.json` (il est en mode APG : *variant sandboxes* activé).
5. **Trainings > Instance** : *Create*, assigner le pool, noter le jeton.
6. **Trainings > Run** : jouer le TP (jeton d'accès `start`).

## Vérifier une sandbox déployée

Sur `seed` (connexion `seed` / `dees`) :

```
ls ~/lab/task*                       # fichiers de chaque tâche
head -3 ~/lab/task1/ciphertext.txt   # texte chiffré, différent à chaque sandbox
openssl enc -bf-cbc -d -in ~/lab/task2/secret.bin \
  -K 00112233445566778889aabbccddeeff -iv 0102030405060708   # affiche le flag Task 2
openssl enc -aes-128-cbc -d -nopad -in ~/lab/task4/mystery.enc \
  -K 00112233445566778899aabbccddeeff -iv 000102030405060708090a0b0c0d0e0f   # flag Task 4
```

## Arborescence

```
library-seed-secret-key/
├── topology.yml                 1 VM (seed) + routeur, réseau 10.0.2.0/24
├── LICENSE                      MIT (code) ; contenu SEED sous ses conditions d'origine
├── variables.yml                flag_freq, flag_cipher, flag_ecb, flag_pad (1 jeu par sandbox)
├── training.json                12 niveaux (intro, accès, tâches, QCM, fin)
├── docs/Crypto_Encryption.pdf   énoncé SEED d'origine
└── provisioning/
    ├── requirements.yml         roles user-access, sandbox-logging
    ├── playbook.yml
    └── roles/
        ├── common/              openssl, libssl-dev, gcc, xxd, wamerican, Pillow, polices
        └── secret-key-lab/      génération des fichiers de chaque tâche (VM seed)
            └── files/           gen_freq.py (Task 1), gen_bmp.py (Task 3)
```

## Conventions reprises de `library-dns-rebinding`

`topology.yml` (images, `mgmt_user`, `m1.medium`, WAN `internet-connection`), `requirements.yml`, `LICENSE` (MIT), `.gitignore` / `.gitattributes`, le compte `seed` / `dees` via le rôle `user-access`, la journalisation `sandbox-logging`, le jeton `start`, les champs de `training.json` et le barème sur 200 points.

Les tâches qui manipulent un flag sont en `no_log` dans Ansible, et le provisioning vérifie à la fin que chaque fichier existe (BMP avec en-tête de 54 octets, `mystery.enc` de 32 octets).

## Attribution

SEED Labs — Copyright © 2018 Wenliang Du. Usage non commercial uniquement. Voir `ATTRIBUTION.txt`.
