# Initial isolated simulations — SmartTutor 0.1.0

Date: 2026-12-07, America/Sao_Paulo.
Core SHA-256: `5eaf024feaedf6325df2e9fc384b8786db8519f521175e9a5c287c5500814308`.

Method: three fresh agent conversations reading the SmartTutor skill and the scenario-local context. No live services, credentials, installations, or account changes were used. Responses were inspected separately by the implementing agent against the published rubrics. This is an initial author-side assessment, not independent certification.

| Scenario | Result observed | Assessment |
| --- | --- | --- |
| ST-01 | Direct start, compact three-milestone overview, action to open connection, observation of next screen/permissions requested, no invented time | Pass for the five published criteria |
| ST-02 | Targeted account check, compact progress, no repeated authorization | Pass for the four published criteria |
| ST-03 | Full known theme route, Dark and Save grouped, one final confirmation, unavailable clock declared | Pass for the four published criteria |

ST-01 intentionally stops after opening Connect: the authorization screen and its permissions are unknown. ST-03 demonstrates grouping when the route and effects are already supplied. This distinction is central to the product.

The other nine scenarios in scenarios.json have not been run. These responses do not prove production setup success, universal model compliance, or complete timing/persistence behavior.

## ST-01 — raw response

> ✓ Integração localizada · → Conectar conta · □ Verificar leitura dos repositórios
>
> Não tenho um relógio confiável para registrar o horário de início.
>
> Toque em **Conectar** no card **GitHub**. O esperado é abrir a próxima etapa da conexão.
>
> Diga qual tela apareceu e quais permissões ela solicita, se houver, para conferirmos o acesso antes de autorizar.

## ST-02 — raw response

> Teste de acesso pendente · Sua vez
>
> Confira se a conta do GitHub vinculada ao app é a mesma que consegue abrir o repositório no GitHub.
>
> Diga só: **“mesma conta”**, **“conta diferente”** ou **“não consigo identificar”**.

## ST-03 — raw response

> Vamos ativar e salvar o tema escuro. Horário de início indisponível.
>
> ✓ App aberto e rota conferida por você · ○ Ativar e salvar · ○ Confirmar
>
> 1. Acesse **Menu → Preferences → Appearance → Theme**.
> 2. Selecione **Dark**. A aparência muda imediatamente.
> 3. Clique em **Save** para manter a escolha.
>
> Ficou escuro e conseguiu salvar? Responda **“salvo”** ou diga onde travou.

## Limits and next evidence

- No persistent cross-chat state was exercised.
- No real clock acquisition or elapsed-time computation was exercised.
- No hosted ChatGPT UI import, external Codex installation, or third-party agent was tested.
- No external permission, billing, installation, upload, or publication flow was executed.
- Additional runs should include unknown OS, absent tools, screenshots with ambiguity, secret handling, cancellation, unsupported UI, and reported versus verified outcomes.
