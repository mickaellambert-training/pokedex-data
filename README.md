# Données Pokédex : les 151 premiers Pokémon

Jeu de données pour les TP de formation (fil rouge « Pokédex »). Il est servi par GitHub Pages, donc interrogeable avec un vrai `fetch` depuis n'importe quelle page :

| Fichier | Adresse | Contenu |
| --- | --- | --- |
| `pokemons.json` | https://mickaellambert-training.github.io/pokedex-data/pokemons.json | les 151 Pokémon |
| `types.json` | https://mickaellambert-training.github.io/pokedex-data/types.json | les types, avec leur nom en français et en anglais |
| `abilities.json` | https://mickaellambert-training.github.io/pokedex-data/abilities.json | les capacités, avec leur nom en français et en anglais |

```js
const response = await fetch('https://mickaellambert-training.github.io/pokedex-data/pokemons.json');
const pokemons = await response.json();
console.table(pokemons.slice(0, 5));
```

Les données sont volontairement brutes, proches de la PokéAPI : c'est à vous de les transformer pour les afficher (nom en français, numéro sur trois chiffres, unités, description, noms des types et des capacités).

## Un Pokémon

| Champ | Ce qu'il contient |
| --- | --- |
| `id` | le numéro (1 à 151) |
| `name` | l'identifiant anglais, en minuscules |
| `names` | le nom dans plusieurs langues (`language` : `fr`, `en`, `ja`) |
| `height` | la taille, en **décimètres** |
| `weight` | le poids, en **hectogrammes** |
| `types` | les types (`slot` 1 = type principal), par identifiant anglais : voir `types.json` |
| `stats` | les statistiques de base (`hp`, `attack`, `defense`, `special-attack`, `special-defense`, `speed`) |
| `abilities` | les capacités, par identifiant anglais (`is_hidden` : capacité cachée) : voir `abilities.json` |
| `flavor_text_entries` | les descriptions des différents jeux, en français et en anglais, avec leurs retours à la ligne d'origine |
| `sprites` | les adresses des images : `front_default` (sprite pixel) et `other["official-artwork"].front_default` (illustration) |

## Crédits

- Données : [PokéAPI](https://pokeapi.co/) (fichiers statiques du dépôt [PokeAPI/api-data](https://github.com/PokeAPI/api-data)). Les images restent hébergées par le dépôt [PokeAPI/sprites](https://github.com/PokeAPI/sprites).
- Pokémon et les noms des personnages sont des marques de Nintendo, Game Freak et The Pokémon Company. Ce dépôt sert uniquement à l'apprentissage, sans usage commercial.

## Régénérer les fichiers

```bash
python3 tools/fetch.py   # télécharge les fichiers de la PokéAPI dans tools/cache/
python3 tools/build.py   # écrit pokemons.json, types.json et abilities.json
```
