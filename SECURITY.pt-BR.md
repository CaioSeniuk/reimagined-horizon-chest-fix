# Segurança

[English](SECURITY.md)

Você não precisa confiar em nós. Confira o script antes de executá-lo:

1. **Baixe, leia e só então execute**, em vez de mandar direto para o Python:

   ```bash
   curl -fsSLO https://raw.githubusercontent.com/CaioSeniuk/reimagined-horizon-chest-fix/v1.0.0/fix_chests.py
   less fix_chests.py
   python3 fix_chests.py
   ```

2. **Compare o resultado com o pacote oficial.** A partir de um clone, isto lista todas as diferenças e falha se algo além
   dos baús mudou:

   ```bash
   python3 fix_chests.py -o fixed.zip
   python3 tests/compare_with_official.py fixed.zip
   ```

3. **Veja as verificações públicas.** O [GitHub Actions](https://github.com/CaioSeniuk/reimagined-horizon-chest-fix/actions/workflows/verify.yml)
   roda os testes e essa comparação nas máquinas do GitHub a cada mudança e toda semana. Os registros são públicos.

## O que o script faz

- Baixa o Reimagined da página do autor no Modrinth e para se o SHA-512 não for o esperado
- Grava um único `.zip` novo e nunca sobrescreve um arquivo

Ele usa só a biblioteca padrão do Python. Não usa `sudo`, não executa outros programas, não lê outros arquivos, não envia
dados e não inicia com o sistema.

## O que isto não prova

Nenhuma verificação automática prova que um software não tem código malicioso. A comparação mostra que o pacote só perdeu
os arquivos de baú; ela não analisa o Reimagined original.

## Relatar um problema

[Abra uma issue](https://github.com/CaioSeniuk/reimagined-horizon-chest-fix/issues).
