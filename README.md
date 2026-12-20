# -Desafio_Ransomware_Keylogger_DIO2026.
Módulos Estudados
1. Ransomware Simulado (Impacto e Reversibilidade)
Objetivo: Demonstrar o ciclo de bloqueio e recuperação de arquivos de teste em um diretório isolado.

Conceito: Criptografia simétrica/assimétrica aplicada a arquivos de amostra, geração de aviso informativo e validação do fluxo de restauração a partir de chave/backup controlado.

2. Keylogger Simulado (Observabilidade e Exfiltração)
Objetivo: Compreender mecanismos de captura de entrada em ambiente local e os vetores de saída de dados.

Conceito: Registro de eventos de teclado em arquivo de laboratório, discussão sobre técnicas de ocultação e canais de notificação/envio automatizado, priorizando controles de bloqueio e monitoramento.

Reflexão sobre Defesa e Mitigação
Controle de Execução e Endpoint: Antivírus/EDR com análise comportamental, listas de permissão e proteção de pastas críticas.

Rede e Segmentação: Firewall, bloqueio de egressos não autorizados e monitoramento de anomalias em e-mail/API.

Isolamento: Sandboxing e máquinas virtuais descartáveis para validação de artefatos.

Resiliência e Pessoas: Backups offline/imutáveis (regra 3-2-1), MFA e treinamento contínuo contra engenharia social.

Como Executar (Ambiente Controlado)
Provisione uma máquina virtual isolada sem acesso a dados produtivos.

Crie apenas arquivos fictícios dentro de uma pasta de teste dedicada.

Revise os scripts antes da execução e valide a restauração completa ao final.
