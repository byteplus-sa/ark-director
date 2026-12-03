# Seed TTS 3.0 Language Coverage

**Write speech in the intended language.** Preserve intentional code-switching
and translate only when requested. For mixed-language speech, leave a single
forced language selection unset when the chosen interface supports it.

This reference describes language coverage for authoring, not interface
settings. Coverage does not guarantee perfect language detection, pronunciation,
voice availability, or accent fidelity.

## Language Coverage (101)

Names follow the supplied English inventory. Codes and groups reproduce
the internal multilingual reference, revision 135, checked on 2026-11-13.
P0 has 15 entries, P1 has 7, P2 has 32, and P3 has 47. The groups are source
labels, not documented quality or endpoint-access guarantees.

| Language or Regional Variant | Code | Source Group |
| --- | --- | --- |
| Afrikaans | `af` | P2 |
| Albanian | `sq` | P2 |
| Amharic | `am` | P3 |
| Arabic | `ar` | P0 |
| Armenian | `hy` | P3 |
| Assamese | `asm` | P3 |
| Asturian | `ast` | P3 |
| Azerbaijani | `az` | P2 |
| Belarusian | `be` | P3 |
| Bengali | `bn` | P2 |
| Bosnian | `bs` | P3 |
| Bulgarian | `bg` | P2 |
| Burmese | `my` | P2 |
| Cape Verdean Creole | `kea` | P3 |
| Catalan | `ca` | P2 |
| Cebuano | `ceb` | P3 |
| Chichewa | `ny` | P3 |
| Chinese | `zh` | P0 |
| Croatian | `hr` | P2 |
| Czech | `cs` | P2 |
| Danish | `da` | P2 |
| Dutch | `nl` | P1 |
| English | `en` | P0 |
| Estonian | `et` | P2 |
| Filipino | `fil` | P1 |
| Finnish | `fi` | P2 |
| French | `fr` | P0 |
| Galician | `gl` | P3 |
| Georgian | `ka` | P3 |
| German | `de` | P0 |
| Greek | `el` | P2 |
| Gujarati | `gu` | P3 |
| Hausa | `ha` | P3 |
| Hebrew | `he` | P2 |
| Hindi | `hi` | P2 |
| Hungarian | `hu` | P2 |
| Icelandic | `is` | P2 |
| Igbo | `ig` | P3 |
| Indonesian | `id` | P0 |
| Italian | `it` | P1 |
| Japanese | `ja` | P0 |
| Javanese | `jv` | P3 |
| Kamba | `kam` | P3 |
| Kannada | `kn` | P3 |
| Kazakh | `kk` | P2 |
| Khmer | `km` | P2 |
| Korean | `ko` | P0 |
| Kyrgyz | `ky` | P3 |
| Lao | `lo` | P3 |
| Latvian | `lv` | P2 |
| Lingala | `lin` | P3 |
| Lithuanian | `lt` | P2 |
| Luganda | `lug` | P3 |
| Luo | `luo` | P3 |
| Luxembourgish | `lb` | P3 |
| Macedonian | `mk` | P3 |
| Malay | `ms` | P0 |
| Malayalam | `ml` | P3 |
| Maltese | `mt` | P3 |
| Maori | `mi` | P3 |
| Marathi | `mr` | P3 |
| Mongolian | `mn` | P3 |
| Nepali | `ne` | P3 |
| Nigerian Fulfulde | `fuv` | P3 |
| Northern Sotho | `nso` | P3 |
| Norwegian | `no` | P2 |
| Occitan | `oci` | P3 |
| Odia | `ory` | P3 |
| Pashto | `ps` | P3 |
| Persian | `fa` | P2 |
| Polish | `pl` | P1 |
| Portuguese (Brazil) | `pt-BR` | P0 |
| Portuguese (Portugal) | `pt-PT` | P0 |
| Punjabi (Pakistan) | `pa-PK` | P2 |
| Romanian | `ro` | P2 |
| Russian | `ru` | P1 |
| Serbian | `sr` | P2 |
| Shona | `sn` | P3 |
| Sindhi | `sd` | P3 |
| Slovak | `sk` | P2 |
| Slovenian | `sl` | P2 |
| Sorani Kurdish | `ku` | P3 |
| Spanish (Mexico) | `es-MX` | P0 |
| Spanish (Spain) | `es-ES` | P0 |
| Swahili | `sw` | P2 |
| Swedish | `sv` | P1 |
| Tajik | `tg` | P3 |
| Tamil | `ta` | P3 |
| Telugu | `te` | P3 |
| Thai | `th` | P0 |
| Turkish | `tr` | P1 |
| Ukrainian | `uk` | P2 |
| Umbundu | `umb` | P3 |
| Urdu | `ur` | P2 |
| Uzbek | `uz` | P2 |
| Vietnamese | `vi` | P0 |
| Welsh | `cy` | P3 |
| Wolof | `wol` | P3 |
| Xhosa | `xh` | P3 |
| Yoruba | `yo` | P3 |
| Zulu | `zu` | P3 |

## Authoring Boundaries

**Codes identify catalogue entries, not prompting controls.** Do not insert
language names as inline tags or assume that a coverage code is an accepted
setting in every interface. Do not silently substitute one regional variety
for another or promise that generic Spanish or Portuguese guarantees the
requested accent.

For Filipino, write the requested-language speech and preserve deliberate
Tagalog-English mixing only when Taglish is requested.
For languages absent from the inventory, state that coverage is undocumented.

Source: user-supplied internal multilingual reference snapshot, revision 135,
checked on 2026-11-13. The internal-only link is omitted from this portable
bundle. The supplied snapshot works offline; it is not a live capability
verification.
