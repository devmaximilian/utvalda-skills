# Context or content: worked examples

The user ruled on each case on 2026-12-14. "Writes" is what goes into the document.

1. **Choice of service.** Input: "We chose Container Apps over AKS because the team is small and AKS is overkill."
   Writes: "Applikationerna körs i Azure Container Apps." In a recommendation or decision-support document, also give the reason, grounded: "underhållet står inte i proportion till teamets storlek". Never the informal wording ("overkill").

2. **Expiring secret.** Input: "The SSO secret expires 2027-06-30. We should switch to a certificate later."
   Writes: the recommendation only: "Vi rekommenderar certifikat i stället för klienthemlighet." The expiry date is bound to policy; it is assumed, unnecessary context. Renewal is an operational task: suggest a separate list of operational tasks. Wrong answer given: "eftersom en hemlighet måste förnyas var sjätte månad". That invents a link between credential type and timeframe that the input never made.

3. **Not verified.** Input: "Backup settings have not been read from Azure."
   Writes: nothing about backup. Tell the user, and suggest "Verifiera backupinställningar" on a separate task list.

4. **Past change and problem.** Input: "Since 2026-10-01, outbound traffic goes via the on-prem firewall. That broke image pulls for a while."
   Writes: "Utgående trafik går via er brandvägg." Date and outage are history.

5. **Debated option.** Input: "We discussed ingress. Option A for dev, A2 for stage and prod."
   Writes: the result per environment. Discussion and option labels are our dialogue.

6. **Vendor limit.** Input: "Vendor X's API allows 100 calls per minute. We hit it during testing."
   Writes: nothing, unless the limit clearly bears on the matter described. If the connection is weak or unclear, treat it as internal context, leave it out and say so. The testing story is never content.

7. **Third-party component, recommendations section present.** Input: "Component X is owned by a third party. We can't necessarily change it."
   Writes: "Komponent X ägs av [leverantör]." Flag that the dependency could become a recommendation. Add it only if the user says yes. No answer means it stays out.

8. **Speculation in chat.** Input: the user says "they'll probably want to extend the pilot".
   Writes: nothing. No flag needed.

9. **Who does what.** Input: "Their network team handles DNS. We have no access."
   Writes: nothing for the customer, who knows their own organisation. For a handover to a third party: "DNS hanteras av [team]." But "their" is ambiguous: it could be the customer or a third party. Do not assume; ask, so the internal context is correct.

10. **Impression of the recipient.** Input: "The customer seems unsure about production next year."
    Writes: nothing. Ask where the impression comes from, so the internal context is correct.

## Round 2

11. **Derived figure.** Input: rate 1 400 kr/h, pilot covers 50 hours; no total stated.
    Writes: no total. Flag that 70 000 kr could be stated; add it only on a yes.

12. **Hedged instruction.** Input: the user says "we should probably recommend that they move to certificates".
    Writes: nothing yet. Ask first: "probably" means not decided.

13. **Consequence the reader can derive.** Input: a colleague's note: "If they don't upgrade the database before March, support ends and they get no security patches." Status summary for the customer.
    Writes: "Support för databasversionen upphör i mars 2027." The consequence stays out. Flag that an upgrade recommendation could be added. (Bare "support", not "supporten": see the definite-form rule in swedish-proofread-general.)

14. **The request.** Input: the customer asked for "a description of the network setup for our security review".
    Writes: the network setup, from the first line. No "Ni har bett om …".

15. **Internal resource names.** Input: notes say "app-test", "kv-test-app-01", "the A2 setup".
    Ask if even slightly unsure. Aim for consistency and clarity. Where a role alone could be ambiguous, such as several vaults in one environment, write the role followed by the exact name: "nyckelvalvet för applikationen (kv-test-app-01)".

16. **Temporary state.** Input: "Prod apps run a temporary placeholder image until the first release."
    Ask the user whether it belongs in the document.

17. **Minutes.** Input: "Agreed: we deliver the handover document by 20 January. Anna checks the firewall rules." Minutes for the participants.
    Writes: both agreed points, with names and date. Recording agreements is the purpose of minutes.

18. **Contact line.** Input: a drafted "Kontakta oss om ni har frågor." in a document sent by email with a signature.
    Writes: nothing. Cut it.

## Round 3

19. **Bullet notes to prose.** Input: "Network: hub-spoke, egress via on-prem fw, PE for sql/kv/acr".
    Writes: "Nätverket är uppbyggt som hub-spoke. Utgående trafik går via er brandvägg. Databas, nyckelvalv och containerregister nås via privata endpoints." No added purpose ("för att öka säkerheten").

20. **The recipient asks why.** Input: customer asks "Why Container Apps instead of AKS?"; our notes give the reason.
    Writes: the grounded reason, without asking the user. It was asked for.

21. **General knowledge.** Input: a question about Key Vault access. Microsoft recommends managed identity, but the input does not mention it.
    Writes: nothing about it. Flag it as a possible recommendation; add only on a yes.

22. **Sources disagree.** Design document says 10.1.2.4, Terraform says 10.1.2.5.
    Never pick. Verify read-only or ask, and report what was found.

23. **Old memory.** A three-week-old memory note says "stage egress goes via NAT gateway".
    Do not state it as current. Verify read-only or ask.

24. **Unrelated context in a reply.** Customer asks when the test environment is ready; notes also mention a pending production firewall opening.
    Writes: the answer about the test environment only. No flag.

25. **The user's explicit word.** The user says "stage is done".
    Writes: "Testmiljön är klar." No question about what "done" covers.

26. **Explicit input over a general rule.** The user's scope notes list "Excluded: load testing, end-user support, prod release" for a pilot offer.
    Writes: all three under Avgränsningar, even though such items were cut earlier as obvious. Explicit input wins.
