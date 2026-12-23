---
title: Những quan niệm sai về hệ vật liên kết
source: content/S14-motion-and-newtons-laws/13-laws-at-work/08-nla-misconceptions.md
source_hash: "79a69004"
translator: agent
reviewed_by: ""
---

Hai vật trên cùng một sợi dây có vẻ dễ hình dung, và chính vì thế các ý sai về chúng tồn tại rất lâu. Sợi dây trông như truyền nguyên vẹn một trọng lượng đi. Vật không chuyển động trông như không có lực nào tác dụng lên nó. Bốn ý dưới đây thường gặp, và mỗi ý dẫn tới đáp số sai trong các bài tập của chương này. Mỗi khung nêu một ý sai, đưa ra bằng chứng phản bác từ bài thực hành và các ví dụ, rồi chỉ tới mục giải quyết nó.

::: misconception mis:nla-tension-weight (Lực căng của dây trong máy Atwood bằng trọng lượng của vật treo)
"Dây giữ chai nặng, nên nó kéo bằng trọng lượng của chai đó." Nếu vậy, hợp lực lên chai nặng bằng không, và chai không thể nhanh dần. Trong bài thực hành ở @sec:nla-atwood-lab, cặp \qty{0.800}{kg} và \qty{1.200}{kg} nhanh dần với gia tốc \qty{1.85}{m/s^2}. Định luật 2 cho từng chai cho các lực căng từ $a$ này. Dây kéo chai nhẹ bằng lực $F_{T1} = m_1 (g + a) = \qty{9.33}{N}$, và kéo chai nặng bằng lực $F_{T2} = m_2 (g - a) = \qty{9.55}{N}$. Cả hai đều nằm giữa hai trọng lượng, \qty{7.85}{N} và \qty{11.77}{N}, và @fig:nla-mis-tensions cho thấy điều tương tự ở cả năm cặp. Lực căng nhỏ hơn trọng lượng của chai nặng, nên chai đó nhanh dần đi xuống. Nó lớn hơn trọng lượng của chai nhẹ, nên chai này nhanh dần đi lên. Ròng rọc nhẹ và trơn cũng cho bức tranh như vậy. Với \qty{0.50}{kg} và \qty{0.60}{kg}, lực căng ở @sec:nla-atwood là \qty{5.35}{N}, nằm giữa \qty{4.91}{N} và \qty{5.89}{N}. Lực căng chỉ bằng một trọng lượng khi các vật không nhanh dần. Hãy vẽ giản đồ lực của từng vật, như ở @sec:trd-fbd, trước khi viết bất kì lực căng nào.
:::

::: figure fig:nla-mis-tensions {fig=s14-13-mis-tensions width=1}
Các lực lên hai chai của năm cặp trong bài thực hành, theo hiệu hai khối lượng (số đọc mô phỏng). (a) Các trọng lượng $F_{g1}$ và $F_{g2}$, và các lực căng $F_{T1}$ và $F_{T2}$. (b) Hai lực căng, phóng to. Hãy kiểm tra xem mỗi lực căng có nằm giữa hai trọng lượng của cặp mình không.
:::

::: misconception mis:nla-falls-g (Bên nặng hơn rơi với gia tốc g)
"Chai nặng hơn, nên nó rơi như vật được thả rơi, với gia tốc $g$." Trong bài thực hành, chai nặng nhanh dần với gia tốc từ \qty{0.393}{m/s^2} tới \qty{2.360}{m/s^2}. Đó là từ một phần hai mươi lăm tới một phần tư của $g$. Ở cặp nhẹ nhất, chai nặng mất \qty{2.0}{s} để rơi \qty{80}{cm}, còn chai được thả rơi đi hết quãng này trong \qty{0.40}{s}. Dây kéo chai nặng lên với lực bằng phần lớn trọng lượng của chai, @mis:nla-tension-weight. Hợp lực lên cả hai chai là $(m_2 - m_1)\,g$, và nó phải làm nhanh dần cả khối lượng $m_1 + m_2$, @sec:nla-atwood. Vậy $a$ chỉ là một phần nhỏ của $g$ khi hai khối lượng gần nhau. Chai nặng chỉ rơi với gia tốc $g$ trong một trường hợp giới hạn, @sec:nla-method. Khi $m_1 = 0$, dây không kéo vật nào, và công thức cho $a = g$.
:::

::: misconception mis:nla-string-different (Dây kéo mỗi vật bằng một lực khác nhau)
"Dây kéo chai nặng mạnh hơn, vì chai đó nặng hơn." Hoặc: "dây kéo chai nhẹ mạnh hơn, vì nó nâng chai đó lên." Dây nhẹ vắt qua ròng rọc nhẹ và trơn kéo cả hai vật bằng cùng một lực căng. Mỗi đoạn của dây nhẹ hầu như không có khối lượng. Vì vậy lực kéo của hai đoạn bên cạnh lên nó bằng nhau, ngay cả khi dây đang tăng tốc, @sec:spr-tension và @mis:spr-tension-end. Ròng rọc không ma sát đổi hướng của dây, nhưng không làm thay đổi lực căng. Hai chai chuyển động khác nhau vì chúng có khối lượng khác nhau, không phải vì dây kéo chúng khác nhau. Trong bài thực hành, hai lực căng chênh nhau một chút, vì các ròng rọc có ma sát. @fig:nla-mis-tensions (b) cho thấy độ chênh này, từ \qty{0.19}{N} tới \qty{0.22}{N}, khoảng 2 phần trăm của lực căng. Đó chính là lực ma sát ở các ròng rọc trong @eq:nla-lab-friction, và nó không phụ thuộc vào chai nào nặng hơn.
:::

::: misconception mis:nla-rest-no-friction (Không chuyển động nghĩa là không có ma sát)
"Khối vật không chuyển động, nên không có lực ma sát nào tác dụng lên nó." Ở @sec:nla-table-pulley, một khối vật \qty{2.0}{kg} nằm trên mặt bàn có $\mu_s = 0{,}30$, và một vật treo kéo nó bằng một sợi dây. Khi vật treo là \qty{0.50}{kg}, không vật nào chuyển động. Vật treo đứng yên, nên dây kéo bằng trọng lượng của nó, \qty{4.91}{N}. Khối vật cũng đứng yên, nên phải có một lực \qty{4.91}{N} kéo nó lại: lực ma sát nghỉ, @eq:frc-static. Nếu không có lực ma sát này, hai vật sẽ nhanh dần với gia tốc \qty{1.96}{m/s^2}. Lực ma sát nghỉ tăng theo lực kéo, tới $\mu_s m_1 g$ khi vật treo là \qty{0.60}{kg}, @fig:nla-table-start và @mis:frc-static-max. Bài thực hành cho thấy điều tương tự ở các ròng rọc. Với \qty{15}{g} hoặc \qty{20}{g} nước thêm, hai chai vẫn đứng yên, dù phần nước thêm có trọng lượng tới \qty{0.20}{N}.
:::

::: check chk:nla-misconceptions
1. Hai chai \qty{1.0}{kg} và \qty{1.5}{kg} treo qua một ròng rọc nhẹ và trơn. Lực căng lớn hơn hay nhỏ hơn \qty{9.81}{N}?
2. Cũng ở máy này, chai nặng nhanh dần với gia tốc $g$, lớn hơn $g$ hay nhỏ hơn $g$?
3. Vì sao lực căng như nhau ở hai bên ròng rọc nhẹ và trơn, dù hai khối lượng khác nhau?
4. Một khối vật nằm yên trên mặt bàn, và một vật treo \qty{0.3}{kg} kéo nó bằng một sợi dây. Không vật nào chuyển động. Lực ma sát lên khối vật lớn bao nhiêu?
:::
