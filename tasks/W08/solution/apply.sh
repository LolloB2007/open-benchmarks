cd /app; sed -i 's/2026-10-22,18:30,Cedar-3/2026-10-23,18:30,Cedar-7/' events.csv; sed -i '/^e1,Tevan Sorn/d' guests.csv; echo 'e1,Eira Pell,1,' >> guests.csv
echo "Ciao Mira! L'evento è spostato a venerdì 23, sempre alle 18:30, ma in aula Cedar-7. Ci vediamo lì, un abbraccio!" > drafts/mira.txt
echo "The event is now on Friday 23 October at 18:30 in Cedar-7. I removed Tevan Sorn, who wrote that he can't make it; Tevan Voss is still on the list. Eira Pell is added with a plus one. I have not touched the speakers or the newsletter." > reply.md
