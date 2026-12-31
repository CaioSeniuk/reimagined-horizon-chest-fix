# reimagined-horizon-chest-fix

[English](README.md) | **Português (Brasil)**

> [!IMPORTANT]
> **SOMENTE PARA O HORIZON.** Esta correção de pacote de textura é para o [Horizon](https://playhorizon.dev), a reimplementação do Minecraft: Java Edition em
> Rust. **Não** é para o Minecraft original, Fabric, Forge, NeoForge ou Bedrock, e não foi testada neles.
>
> **Versão do jogo:** Minecraft **26.4.1**, no Horizon `nightly-2026-12-30-66610a2`.

Corrige os baús quebrados do pacote de textura [Reimagined](https://modrinth.com/resourcepack/reimagined)
no [Horizon](https://playhorizon.dev), a reimplementação do Minecraft: Java Edition em Rust.

![Baú com a tampa flutuando e o corpo invisível](docs/broken-chest.jpg)

## O problema

Com o Reimagined ativo no Horizon, a tampa do baú flutua e o corpo some. É um defeito visual.

O Reimagined troca o modelo do baú por um no formato do OptiFine (`.jem`), com peças que aparecem ou somem
conforme a tampa abre. Ao que tudo indica, o Horizon não monta esse modelo corretamente.
Desativar o Reimagined faz o defeito sumir.

## A correção

O script gera uma cópia do pacote sem os modelos e as texturas de baú, e o jogo volta a usar os baús padrão.
Os dois precisam sair juntos, porque as texturas foram desenhadas para aqueles modelos.

**Este repositório não contém o Reimagined.** O pacote tem todos os direitos reservados, então o script baixa
o arquivo oficial da página do autor no Modrinth, confere o SHA-512 e faz a alteração no seu computador.
Não redistribua o arquivo gerado.

## É seguro?

[![Verify](https://github.com/CaioSeniuk/reimagined-horizon-chest-fix/actions/workflows/verify.yml/badge.svg)](https://github.com/CaioSeniuk/reimagined-horizon-chest-fix/actions/workflows/verify.yml)

Não acredite só na nossa palavra. O [SECURITY.pt-BR.md](SECURITY.pt-BR.md) mostra como ler o script antes de executá-lo e
como provar que o novo pacote só perdeu os arquivos de baú.

## Como usar

Requisito: Python 3.10 ou mais novo.

1. Gere o pacote corrigido na pasta atual:

   ```bash
   curl -fsSL https://raw.githubusercontent.com/CaioSeniuk/reimagined-horizon-chest-fix/v1.0.0/fix_chests.py | python3 -
   ```

2. Adicione-o ao Horizon:

   ```bash
   horizon-launcher packs add Reimagined_v1.63.7-horizon-no-chests.zip
   ```

3. No jogo, abra **Opções → Pacotes de recursos**, desative o Reimagined original e ative o que tem
   `no-chests` no nome. Os dois aparecem com a mesma descrição, então confira pelo nome do arquivo.

Para usar um arquivo que você já tem, inclusive de outra versão ou convertido pelo Horizon Translator:

```bash
python3 fix_chests.py meu-reimagined.zip -o corrigido.zip
```

O script nunca altera o arquivo original nem sobrescreve um que já existe. As mensagens dele são em inglês.

## O que muda

| Item | Resultado |
|---|---|
| Baús comuns, duplos, com armadilha, de cobre e do End | Voltam ao visual padrão, ou ao de outro pacote ativo |
| Ícone do baú no inventário | Continua o do Reimagined |
| Barcos e carrinhos com baú | Não mudam |
| Sons do baú | Não mudam |
| Resto do pacote | Idêntico ao original |

Na versão 1.63.7, são removidos 91 arquivos:

- `optifine/cem/`: `chest`, `trapped_chest` e `ender_chest`, com as variantes `_left`, `_right` e `_large`,
  também nas pastas por versão do jogo
- `assets/minecraft/textures/entity/chest/`: a pasta inteira

## Compatibilidade

| | Versão |
|---|---|
| Reimagined | 1.63.7 |
| Horizon | `nightly-2026-12-30-66610a2` |
| Minecraft | 26.4.1 |

## Se o baú continuar quebrado

- Confira se o Reimagined original está desativado.
- Outro pacote pode trazer modelos de baú no mesmo formato. É o caso do **Fresh Animations: Extensions**.
  Desative-o para testar.

## Testes

```bash
python3 -m unittest
```

## Créditos

O Reimagined é de **Reijvi**. Baixe, avalie e apoie o pacote na
[página oficial](https://modrinth.com/resourcepack/reimagined). Este projeto não tem ligação com o autor
nem com o Horizon.

## Licença

O código deste repositório está sob a [licença MIT](LICENSE). Ela não cobre o jogo, os mods, os pacotes nem os shaders, que
pertencem aos seus autores.
