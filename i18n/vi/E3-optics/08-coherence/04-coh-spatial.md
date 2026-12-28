---
title: Tính kết hợp theo không gian
source: content/E3-optics/08-coherence/04-coh-spatial.md
source_hash: "f6a7eb7b"
translator: agent
reviewed_by: ""
---

Young chiếu sáng hai khe bằng ánh sáng Mặt Trời đi qua một lỗ nhỏ trên cánh cửa chớp. Vì sao cần lỗ đó? Không có nó, các vân của hai khe mờ hết. Tới đây chương này đã hỏi ánh sáng giữ pha bao lâu dọc theo chùm tia. Mục này hỏi hai điểm theo bề ngang chùm tia cách nhau bao xa thì ánh sáng ở đó còn giữ nhịp. Câu trả lời phụ thuộc vào góc mà nguồn chiếm, không phụ thuộc vào các màu của nguồn.

## Nguồn có kích thước hữu hạn

Đặt một nguồn điểm trên trục, trước hai lỗ kim cách nhau $d$. Nó cho các vân Young, với tâm sáng nằm trên trục của màn. Giờ dời nguồn ra khỏi trục một chút, sao cho từ hai lỗ kim ta thấy nó dưới góc $\alpha$. Ánh sáng từ nguồn tới một lỗ kim muộn hơn tới lỗ kia, với hiệu đường đi $d\alpha$. Vậy các vân của nó có cùng khoảng vân, nhưng dịch ngang màn một phần $d\alpha/\lambda$ của một vân.

Nguồn thật là tập hợp rất nhiều điểm như vậy. Các điểm khác nhau của đèn gửi ánh sáng với pha không liên quan đến nhau. Vì vậy vân của chúng cộng theo độ rọi năng lượng (@sec:coh-wave-trains). Mỗi điểm cho một hệ vân riêng, dịch một lượng riêng. Khi các độ dịch trải hết một vân, vân sáng của một số điểm rơi vào vân tối của các điểm khác. Màn trở thành màu xám (@fig:coh-finite-source).

::: figure fig:coh-finite-source {fig=e3-08-finite-source width=1 interactive=coh-source-size}
Nguồn rộng làm mờ các vân của hai lỗ kim như thế nào. (a) Các vân trên màn từ năm điểm trải ngang một nguồn dạng dải, mỗi hệ vân dịch theo góc riêng, vẽ bằng nét mảnh. Tổng của chúng, vẽ bằng nét đậm, vẫn có vân, nhưng độ rõ thấp hơn. (b) Như trên với nguồn rộng gấp bốn lần. Các vân của năm điểm giờ trải hết một vân, và tổng của chúng phẳng.
:::

Nguồn được phép rộng bao nhiêu? Xét một dải có độ sáng đều, chiếm góc $\theta_\mathrm{s}$ khi nhìn từ hai lỗ kim. Khi đó các độ dịch trải đều trên khoảng $d\theta_\mathrm{s}/\lambda$ của một vân.

::: derivation der:coh-strip (Vân của nguồn dạng dải)
Một điểm ở góc $\alpha$ cho trên màn độ rọi năng lượng $I_0[1 + \cos(2\pi y d/\lambda L + 2\pi d\alpha/\lambda)]$. Ở đây $y$ là vị trí trên màn, đặt ở khoảng cách $L$. Lấy trung bình theo $\alpha$ từ $-\theta_\mathrm{s}/2$ tới $\theta_\mathrm{s}/2$. Số hạng hằng số giữ nguyên. Với $u = \pi d\theta_\mathrm{s}/\lambda$, trung bình của hàm cosin là
$$ \frac{1}{\theta_\mathrm{s}} \int_{-\theta_\mathrm{s}/2}^{\theta_\mathrm{s}/2} \cos\!\left(\frac{2\pi y d}{\lambda L} + \frac{2\pi d\alpha}{\lambda}\right) \mathrm{d}\alpha = \frac{\sin u}{u}\,\cos\frac{2\pi y d}{\lambda L} . $$
Khai triển cosin của tổng. Pha $2\pi d\alpha/\lambda$ chạy đều từ $-u$ đến $u$, và trung bình cosin của pha này trên khoảng đó là $\sin u/u$. Số hạng chứa sin của pha là hàm lẻ theo $\alpha$, nên mất đi. Các vân giữ nguyên vị trí và khoảng vân, và độ rõ của chúng là $\lvert\sin u/u\rvert$.
:::

Vậy nguồn dạng dải cho các vân có độ rõ
$$ \mathcal{V} = \left\lvert \frac{\sin u}{u} \right\rvert , \qquad u = \frac{\pi d\,\theta_\mathrm{s}}{\lambda} . $$ {#eq:coh-strip}
Các vân biến mất lần đầu ở $u = \pi$, tức khi $d = \lambda/\theta_\mathrm{s}$. Đây cũng là hàm sinc của phổ phẳng ở @eq:coh-flat, giờ với góc thay cho tần số. Nguồn tròn có độ sáng đều, như đĩa của một ngôi sao, cho đường cong tương tự với hàm Bessel:
$$ \mathcal{V} = \left\lvert \frac{2J_1(u)}{u} \right\rvert , \qquad u = \frac{\pi d\,\theta_\mathrm{s}}{\lambda} . $$ {#eq:coh-disc}
Ở đây $\theta_\mathrm{s}$ là đường kính góc của đĩa, và điểm không đầu tiên nằm ở $d = 1{,}22\lambda/\theta_\mathrm{s}$. Thừa số 1,22 này cũng xuất hiện trong nhiễu xạ của ánh sáng qua lỗ tròn (@fig:coh-size-visibility).

::: figure fig:coh-size-visibility {fig=e3-08-size-visibility width=1}
Độ rõ của các vân của hai lỗ kim theo $d\theta_\mathrm{s}/\lambda$. Một đường cong ứng với nguồn dạng dải có bề rộng góc $\theta_\mathrm{s}$ (@eq:coh-strip). Đường kia ứng với nguồn tròn có đường kính góc $\theta_\mathrm{s}$ (@eq:coh-disc). Các điểm không đầu tiên nằm ở 1 và 1,22.
:::

## Bề rộng kết hợp

Hai điểm theo bề ngang chùm tia chỉ cho vân khi chúng gần nhau hơn khoảng $\lambda/\theta_\mathrm{s}$. Tính chất này của ánh sáng là **tính kết hợp theo không gian**, và khoảng cách đó là **bề rộng kết hợp**:
$$ d_\mathrm{c} = \frac{\lambda}{\theta_\mathrm{s}} . $$ {#eq:coh-width}
Nguồn rộng $b$ ở khoảng cách $R$ chiếm góc $\theta_\mathrm{s} = b/R$, nên $d_\mathrm{c} = \lambda R/b$. Ánh sáng của một nguồn kết hợp trên vùng rộng dần khi nó đi xa. Độ trải màu của ánh sáng quyết định tính kết hợp theo thời gian. Góc của nguồn quyết định tính kết hợp theo không gian. Đó là hai tính chất riêng biệt. Ánh sáng Mặt Trời có độ dài kết hợp ngắn. Nhưng sau lỗ càng nhỏ, bề rộng kết hợp càng lớn.

| Nguồn | Góc $\theta_\mathrm{s}$ (rad) | $d_\mathrm{c}$ |
| --- | --- | --- |
| Bóng đèn thủy tinh mờ rộng \qty{5}{cm}, ở cách \qty{2}{m} | $2{,}5 \times 10^{-2}$ | \qty{22}{\micro m} |
| Mặt Trời | $9{,}30 \times 10^{-3}$ | \qty{59}{\micro m} |
| Lỗ rộng \qty{0.5}{mm}, ở cách \qty{1}{m} | $5{,}0 \times 10^{-4}$ | \qty{1.1}{mm} |
| Betelgeuse | $2{,}29 \times 10^{-7}$ | \qty{2.4}{m} |
| Ngôi sao giống Mặt Trời ở cách 10 parsec | $4{,}5 \times 10^{-9}$ | \qty{120}{m} |

: Bề rộng kết hợp $d_\mathrm{c} = \lambda/\theta_\mathrm{s}$ của vài nguồn ở \qty{550}{nm}. Góc của Mặt Trời là đường kính chia cho khoảng cách. Góc của Betelgeuse là góc mà Michelson và Pease tìm được [@michelson1921]. {#tbl:coh-widths}

## Vân Young với ánh sáng Mặt Trời

Ánh sáng Mặt Trời chiếu lên hai khe cách nhau một milimét không cho vân. Lí do là Mặt Trời chiếm góc gần một phần trăm radian. Một lỗ nhỏ đặt giữa Mặt Trời và hai khe thu hẹp góc này, và các vân trở lại.

::: example ex:coh-sun-width (Bề rộng kết hợp của ánh sáng Mặt Trời)
Mặt Trời có đường kính \qty{1.392e9}{m} ở khoảng cách \qty{1.496e11}{m}. Tìm khoảng cách giữa hai lỗ kim mà ở đó các vân của ánh sáng Mặt Trời màu lục, \qty{550}{nm}, biến mất lần đầu. Sau đó cho ánh sáng Mặt Trời đi qua một lỗ rộng \qty{0.5}{mm} trước. Lỗ đặt cách \qty{1.0}{m} trước hai khe cách nhau \qty{0.30}{mm}. Tìm độ rõ của vân.

*Lời giải.* Mặt Trời chiếm góc $\theta_\mathrm{s} = \qty{1.392e9}{m}/\qty{1.496e11}{m} = \qty{9.30e-3}{rad}$. Mặt Trời là nguồn tròn, nên theo @eq:coh-disc các vân biến mất lần đầu ở
$$ d = \frac{1.22 \times \qty{550e-9}{m}}{\qty{9.30e-3}{}} = \qty{72}{\micro m} . $$
Muốn thấy vân trong ánh sáng Mặt Trời trực tiếp, hai lỗ kim phải cách nhau vài phần trăm milimét. Lỗ chiếm góc $\theta_\mathrm{s} = \qty{0.5e-3}{m}/\qty{1.0}{m} = \qty{5.0e-4}{rad}$. Khi đó $u = \pi \times \qty{0.30e-3}{m} \times \qty{5.0e-4}{} / \qty{550e-9}{m} = 0{,}857$. Chuỗi $2J_1(u)/u = 1 - u^2/8 + u^4/192$ cho $2J_1(u)/u = 0{,}91$. Các vân rõ nét, với độ rõ 0,91.
:::

## Giao thoa kế sao của Michelson

Ngôi sao là nguồn tròn, quá nhỏ để thấy thành đĩa trong bất kì kính thiên văn nào của năm 1920. Nhưng ta có thể tìm góc này từ vân. Michelson đặt một thanh dầm thép dài 20 foot, khoảng \qty{6.1}{m}, ngang đỉnh kính thiên văn 100 inch ở núi Wilson. Hai gương ngoài trên thanh dầm hứng ánh sáng của ngôi sao ở hai chỗ cách nhau $d$. Hai gương trong gửi cả hai chùm vào kính thiên văn. Kính đưa chúng gặp nhau ở tiêu điểm thành vân (@fig:coh-stellar). Các gương ngoài có thể trượt dọc thanh dầm để thay đổi $d$.

::: figure fig:coh-stellar {fig=e3-08-stellar width=1}
Giao thoa kế sao của Michelson, không theo tỉ lệ. (a) Hai gương ngoài M1 và M4 trên thanh dầm thép cách nhau $d$. Chúng gửi ánh sáng của ngôi sao qua M2 và M3 vào kính thiên văn, và kính tạo vân ở tiêu điểm. (b) Độ rõ theo $d$ với đĩa đều có đường kính góc của Betelgeuse tìm được năm 1920, tính từ @eq:coh-disc ở \qty{575}{nm}. Các vân biến mất ở \qty{3.07}{m}.
:::

Các vân đến từ các gương ngoài, nên độ rõ của chúng tuân theo @eq:coh-disc, với $d$ là khoảng cách giữa hai gương ngoài. Các gương trong chỉ quyết định khoảng vân ở tiêu điểm, đủ rộng để mắt thấy. Ngày 13 tháng 12 năm 1920, Michelson và Pease không thấy vân của Betelgeuse khi hai gương ngoài cách nhau 121 inch [@michelson1921].

::: example ex:coh-betelgeuse (Đường kính của Betelgeuse)
Các vân của Betelgeuse biến mất ở $d = \qty{3.07}{m}$, tức 121 inch. Michelson và Pease lấy bước sóng trung bình của ánh sáng là \qty{575}{nm}. Tìm đường kính góc của ngôi sao. Tìm cả đường kính ở khoảng cách \qty{168}{pc} mà các mô hình hiện đại cho [@joyce2020].

*Lời giải.* Với đĩa đều, @eq:coh-disc cho
$$ \theta_\mathrm{s} = \frac{1.22\,\lambda}{d} = \frac{1.22 \times \qty{575e-9}{m}}{\qty{3.07}{m}} = \qty{2.29e-7}{rad} = 0.047'' , $$
đúng giá trị năm 1921. Một parsec bằng \qty{3.086e16}{m}, nên ngôi sao ở cách \qty{5.18e18}{m}. Vậy đường kính là $\qty{2.29e-7}{} \times \qty{5.18e18}{m} = \qty{1.19e12}{m}$. Con số này gấp khoảng 850 lần đường kính Mặt Trời, và lớn hơn quỹ đạo của Sao Hỏa. Các mô hình hiện đại cho bán kính bằng 764 lần bán kính Mặt Trời [@joyce2020]. Giá trị này nhỏ hơn kết quả trên 10 phần trăm, đúng bằng sai số mà Michelson và Pease đưa ra.
:::

Michelson và Pease lấy thị sai của ngôi sao là $0{,}018''$. Thị sai này cho khoảng cách bằng khoảng một phần ba khoảng cách hiện đại, và họ tìm được 240 triệu dặm. Họ cũng ghi nhận rằng đĩa tối ở mép hơn ở tâm sẽ lớn hơn khoảng 17 phần trăm. Ngôi sao tối hơn ở mép, nên đĩa đều chỉ là mô hình đầu tiên. Ngày nay cùng ý tưởng đó, với các gương hay kính thiên văn cách nhau hàng trăm mét, đo đĩa của nhiều ngôi sao.

::: check chk:coh-spatial
1. Hai lỗ kim cách nhau \qty{0.20}{mm} được chiếu ở \qty{600}{nm} bởi nguồn dạng dải chiếm góc \qty{1.0e-3}{rad}. Tìm độ rõ của các vân.
2. Đèn rộng \qty{1}{cm} ở cách hai khe \qty{3}{m}. Tìm bề rộng kết hợp ở \qty{500}{nm}.
3. Độ trải màu có làm thay đổi bề rộng kết hợp của nguồn không? Điều gì quyết định bề rộng này?
4. Vì sao giao thoa kế sao có các gương ngoài, mà không dùng hai lỗ trên tấm che đặt trước kính thiên văn?
:::
