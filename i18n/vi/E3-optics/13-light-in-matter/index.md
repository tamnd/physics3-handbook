---
title: Ánh sáng trong vật chất
source: content/E3-optics/13-light-in-matter/index.md
source_hash: "d3b9e3fa"
translator: agent
reviewed_by: ""
---

Cho một chùm hẹp ánh sáng Mặt Trời đi qua một lăng kính thủy tinh, chùm ló ra thành một dải màu, với màu tím bị lệch nhiều nhất và màu đỏ lệch ít nhất. Cũng thủy tinh ấy cho mọi ánh sáng nhìn thấy đi qua, nhưng chặn ánh sáng tử ngoại có bước sóng ngắn. Một tấm thủy tinh crown N-BK7 dày \qty{10}{mm} cho đi qua hơn \qty{99}{\%} ánh sáng ở \qty{400}{nm}, nhưng chỉ \qty{30}{\%} ở \qty{300}{nm} [@schott2014nbk7]. Và vào một ngày quang đãng, bầu trời trên đầu ta có màu xanh lam, dù Mặt Trời có màu trắng.

::: figure fig:lim-opening {fig=e3-13-opening width=1}
Ba mặt của ánh sáng trong thủy tinh, tính từ số liệu của SCHOTT cho N-BK7. (a) Ánh sáng trắng qua một lăng kính $60^\circ$ ở góc lệch cực tiểu. Ánh sáng lam \qty{486}{nm} bị lệch $39{,}14^\circ$ và ánh sáng đỏ \qty{656}{nm} bị lệch $38{,}43^\circ$. Chùm tia hình quạt được vẽ rộng gấp năm lần thực tế. (b) Chiết suất của thủy tinh từ \qty{300}{nm} đến \qty{1000}{nm}. Chiết suất lớn hơn ở bước sóng ngắn và tăng nhanh hơn khi tiến về vùng tử ngoại. (c) Phần ánh sáng đi qua được \qty{10}{mm} thủy tinh, không kể sự phản xạ ở hai mặt. Dưới khoảng \qty{330}{nm}, phần này giảm rất nhanh.
:::

Chương 1 đã tìm ra rằng chiết suất của một vật phụ thuộc vào tần số của ánh sáng, vì chỉ các electron nhẹ mới theo kịp một trường biến đổi nhanh như vậy (@sec:lit-matter). Chương 2 đã đo chiết suất bằng lăng kính ở góc lệch cực tiểu, và thấy thủy tinh làm lệch ánh sáng lam nhiều hơn ánh sáng đỏ (@sec:rfr-plates-prisms). Cả hai chương đều chưa nói vì sao. Vì sao chiết suất của thủy tinh phụ thuộc vào màu sắc, và các electron trong thủy tinh làm gì khi ánh sáng đi qua?

Chương này trả lời bằng một mô hình duy nhất: một electron được một lò xo giữ gần nguyên tử của nó và bị trường của ánh sáng làm rung. Trước hết chương dựng mô hình, tìm vectơ phân cực mà các electron dao động tạo ra, rồi từ đó tìm chiết suất $n(\omega)$. Sau đó hai chiết suất đo được của một loại thủy tinh thật cho biết tần số của lò xo (@sec:lim-resonance-glass). Tiếp theo chương xét vùng sát cộng hưởng của lò xo. Ở đó chiết suất trở thành một số phức, với phần thực quyết định tốc độ của sóng và phần ảo quyết định sự hấp thụ. Hai phần này luôn đi cùng nhau (@sec:lim-resonance). Các mục sau khớp **công thức Sellmeier** với chiết suất đo được của thủy tinh và nước, và tìm **số Abbe** của thủy tinh. Chúng theo dõi xung ánh sáng bằng **chiết suất nhóm**, và sự hấp thụ bằng **định luật Beer-Lambert**. Sau đó là kim loại, với các electron tự do đáp ứng được tới **tần số plasma**, rồi đến bầu trời xanh và những đám mây trắng. Một bài thí nghiệm đo sự tán sắc của lăng kính nước bằng ống chuẩn trực của Chương 12 và một chiếc điện thoại, và sáu quan niệm sai khép lại chương.

## Mục tiêu

Sau chương này bạn có thể:

- dựng mô hình dao động tử Lorentz, một electron gắn với lò xo và bị trường của ánh sáng cưỡng bức, rồi từ đó tìm vectơ phân cực và chiết suất $n(\omega)$;
- giải thích tán sắc thường, tán sắc dị thường và sự hấp thụ gần cộng hưởng bằng phần thực và phần ảo của chiết suất;
- khớp công thức Sellmeier với chiết suất đo được của thủy tinh và nước, và tìm số Abbe;
- dùng chiết suất nhóm và vận tốc nhóm trong thủy tinh và trong sợi quang;
- giải thích sự hấp thụ bằng định luật Beer-Lambert, và giải thích màu xanh của bầu trời và màu trắng của mây;
- đo sự tán sắc của lăng kính nước hay lăng kính thủy tinh bằng máy quang phổ dùng điện thoại.

## Bạn đã sẵn sàng chưa?

Chương này dùng dao động cưỡng bức của M2, điện môi của E1, chiết suất và lăng kính của Chương 1 và Chương 2. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc phần mà câu hỏi nêu tên.

::: check chk:lim-ready
1. Một dao động tử tắt dần có tần số riêng $\omega_0$ và hệ số tắt dần $\gamma$ được cưỡng bức ở tần số $\omega$. Viết biên độ phức của nó khi lực là $F_0\cos\omega t$. (M2, @eq:rsn-complex-amplitude)
2. Với dao động tử ở câu 1, chuyển động trễ pha bao nhiêu so với lực khi tần số thấp hơn nhiều so với tần số cộng hưởng, khi đúng bằng tần số cộng hưởng, và khi tần số cao hơn nhiều so với tần số cộng hưởng? (M2, @eq:rsn-lag)
3. Đường cong công suất trung bình của một dao động tử cưỡng bức rộng bao nhiêu, tính từ điểm nửa công suất này đến điểm nửa công suất kia? (M2, @eq:rsn-width)
4. Một điện trường \qty{1.0e4}{V/m} tác dụng lên một điện môi có độ cảm điện $\chi = 1{,}25$. Tìm vectơ phân cực của điện môi. (E1, @eq:cap-chi)
5. Tìm môđun và acgumen của số phức $1/(3 + 4\mathrm{i})$. (M2, @sec:rsn-driven)
6. Một lăng kính $60^\circ$ làm lệch tia sáng $38{,}65^\circ$ ở góc lệch cực tiểu. Tìm chiết suất của lăng kính. (Chương 2, @eq:rfr-min-deviation)
:::

## Dự đoán

::: figure fig:lim-predict {fig=e3-13-predict width=0.8}
Một lăng kính rỗng có thành thủy tinh mỏng được bơm đầy một chất khí. Chất khí có một vạch hấp thụ mạnh duy nhất, nằm trong vùng màu vàng. Ánh sáng trắng chiếu vào lăng kính. Coi không khí bên ngoài như chân không.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi về @fig:lim-predict. Ánh sáng đúng ở vạch bị hấp thụ. Ánh sáng có màu nằm hơi lệch về phía đỏ của vạch đi đâu, và ánh sáng hơi lệch về phía lam đi đâu? Mỗi phần bị lệch nhiều hơn hay ít hơn ánh sáng ở xa vạch, hay bị lệch về phía ngược lại? @sec:lim-resonance cho câu trả lời.
