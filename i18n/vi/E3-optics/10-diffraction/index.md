---
title: Nhiễu xạ
source: content/E3-optics/10-diffraction/index.md
source_hash: "d01fd476"
translator: agent
reviewed_by: ""
---

Hãy dán một sợi tóc ngang qua chùm tia của bút laser đỏ, rồi nhìn lên bức tường cách \qty{2.0}{m}. Bạn không thấy bóng mảnh của sợi tóc. Bạn thấy một hàng đốm sáng chạy ngang bức tường, vuông góc với sợi tóc, với các khoảng tối xen giữa (@fig:dif-opening). Với sợi tóc dày \qty{70}{\micro m}, các khoảng tối cách nhau \qty{18.6}{mm}. Sợi tóc dày hơn làm chúng xích lại gần nhau. Vậy một thước dây trên tường có thể đo độ dày của sợi tóc chính xác tới vài phần trăm, mà không cần kính hiển vi.

::: figure fig:dif-opening {fig=e3-10-opening width=1}
Ánh sáng của bút laser đỏ \qty{650}{nm} trên bức tường cách \qty{2.0}{m} sau một sợi tóc dày \qty{70}{\micro m}, tính toán. (a) Các đốm trên tường, một dải vuông góc với sợi tóc, với phần giữa sáng được vẽ cắt bớt. (b) Độ rọi năng lượng dọc theo dải, theo khoảng cách $y$ tới giữa dải, trên thang cho thấy các đốm yếu. Các khoảng tối cách nhau \qty{18.6}{mm}.
:::

Chương 1 đã gặp cùng hiệu ứng này ở mép của một lưỡi dao cạo, nơi bóng có các vân ở phía được chiếu sáng (@fig:lit-edge-fringes). Chương đó đưa ra quy tắc: một lỗ rộng $a$ làm ánh sáng loe ra một góc khoảng $\lambda/a$ (@eq:lit-spread). Vì sao ánh sáng lại uốn quanh một mép, và làm sao một hàng đốm đo được sợi tóc? Ánh sáng đi qua một mép hoặc một lỗ nhỏ rồi loe vào vùng bóng được gọi là bị nhiễu xạ. Chương này tìm ảnh nhiễu xạ của ánh sáng bằng cách cộng các sóng, như Chương 7 cộng hai chùm và Chương 9 cộng nhiều chùm.

Trước hết, chương thiết lập tổng. Mỗi điểm của lỗ phát ra một sóng con với pha riêng, và số Fresnel cho biết khi nào tổng trở nên đơn giản (@sec:dif-huygens-fresnel). Sau đó chương tìm ảnh nhiễu xạ xa của một khe, với vân sáng giữa và các điểm không tối (@sec:dif-slit). Chương cũng suy ra ảnh nhiễu xạ Airy của lỗ tròn, và giới hạn Rayleigh của kính thiên văn và của mắt (@sec:dif-circle). Tiếp theo, chương dùng nguyên lí Babinet để xét một sợi tóc. Nguyên lí này nối ảnh nhiễu xạ của một vật cản với ảnh nhiễu xạ của một lỗ cùng hình dạng (@sec:dif-babinet). Rồi chương chuyển sang nhiễu xạ Fresnel, ở gần lỗ. Chương chia lỗ tròn thành các vành, mỗi vành là một đới Fresnel, và dựng một bản đới Fresnel hội tụ ánh sáng. Chương cũng tìm ra vết Poisson và các vân ở mép (@sec:dif-fresnel). Chương kết thúc bằng một bài thực hành đo một sợi tóc (@sec:dif-hair-lab).

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu nguyên lí Huygens-Fresnel và cộng các sóng con của một lỗ;
- phân biệt gần với xa bằng số Fresnel, và tìm ảnh nhiễu xạ xa của khe và của lỗ chữ nhật;
- tìm ảnh nhiễu xạ Airy của lỗ tròn và tiêu chuẩn Rayleigh;
- dùng nguyên lí Babinet cho sợi tóc và khe;
- mô tả ảnh nhiễu xạ ở mép, bản đới Fresnel và vết Poisson;
- đo độ rộng của sợi tóc và của khe bằng laser.

## Bạn đã sẵn sàng chưa?

Chương này dùng các phasor của Chương 7, sự loe ra của ánh sáng ở Chương 1 và góc của các tam giác nhỏ. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc mục mà câu hỏi nêu tên.

::: check chk:dif-ready
1. Hai phasor bằng nhau, độ dài 1, lệch pha nhau $90^\circ$. Tìm độ dài của tổng, và độ rọi năng lượng so với một phasor. (Chương 7, @fig:ifr-phasors)
2. Hai sóng từ hai điểm cách nhau \qty{0.10}{mm} đi tới một màn ở xa theo góc $\theta$ so với pháp tuyến. Tìm hiệu đường đi của chúng khi $\sin\theta = 0{,}0065$. (Chương 7, @sec:ifr-young)
3. Ánh sáng \qty{650}{nm} đi qua một khe rộng \qty{0.10}{mm}. Tìm góc loe $\lambda/a$, và độ rộng mà nó thêm vào một vệt sáng trên bức tường cách \qty{2.0}{m}. (Chương 1, @eq:lit-spread)
4. Một cung tròn có độ dài $s$ và quay một góc $\phi$. Tìm bán kính của cung, và độ dài của dây cung thẳng nối hai đầu.
5. Tìm $(\sin x)/x$ với $x = 0{,}1$; $\pi/2$ và $\pi$.
:::

## Dự đoán

::: figure fig:dif-predict {fig=e3-10-predict width=0.8}
Chùm tia của bút laser đỏ đi qua một khe rộng \qty{0.10}{mm} giữa hai lưỡi dao cạo. Trên bức tường cách \qty{2.0}{m}, chùm tia tạo ra một vân sáng giữa với các vân yếu hơn ở hai bên.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi về @fig:dif-predict. Vân sáng giữa trên tường rộng \qty{26}{mm}. Giờ hai lưỡi dao khép lại cho tới khi khe chỉ còn rộng \qty{0.05}{mm}. Vân hẹp đi, giữ nguyên độ rộng, hay rộng ra? Hãy nghĩ thêm về lượng ánh sáng tới được bức tường. @sec:dif-slit cho câu trả lời.
