---
title: Đoàn sóng
source: content/E3-optics/08-coherence/01-coh-wave-trains.md
source_hash: "26efc56f"
translator: agent
reviewed_by: ""
---

Chương 7 nói rằng pha của ánh sáng đèn nhảy ngẫu nhiên (@sec:ifr-two-beams). Ánh sáng giữ một pha trong bao lâu, và các vân ra sao trong thời gian đó? Mục này dựng mô hình ánh sáng của nguồn thật, gồm những đoàn sóng ngắn có pha ngẫu nhiên. Từ mô hình, mục tìm xem các vân của một nguồn mờ đi thế nào khi một đường đi dài thêm. Mục cũng giải thích vì sao hai nguồn hoàn toàn không cho vân.

## Ánh sáng từ nguyên tử

Đèn phát sáng khi các nguyên tử chuyển từ trạng thái kích thích xuống trạng thái thấp hơn. Nguyên tử natri bị kích thích phát ánh sáng vàng trong khoảng \qty{16}{ns}, bằng thời gian sống của trạng thái đó (@tbl:coh-trains). Trong thời gian này trường dao động khoảng $8 \times 10^{6}$ lần, và đầu sóng đi được khoảng \qty{5}{m}. Vậy mỗi nguyên tử phát ra một **đoàn sóng**, tức sóng sin có pha cố định, bắt đầu rồi dừng lại.

| Đại lượng | Giá trị |
| --- | --- |
| Tần số $\nu_0 = c/\lambda$ | \qty{5.090e14}{Hz} |
| Thời gian sống của trạng thái kích thích | \qty{16.2}{ns} |
| Số dao động của trường trong thời gian sống | $8{,}25 \times 10^{6}$ |
| Độ dài của đoàn sóng, $c$ nhân thời gian sống | \qty{4.86}{m} |

: Đoàn sóng của một nguyên tử natri trong đèn, với vạch vàng \qty{589.0}{nm}. Thời gian sống là của trạng thái kích thích, lấy từ Cơ sở dữ liệu Phổ nguyên tử NIST. {#tbl:coh-trains}

Đèn thật có rất nhiều nguyên tử, và mỗi nguyên tử phát đoàn sóng vào thời điểm riêng với pha riêng. Va chạm giữa các nguyên tử cắt ngắn nhiều đoàn sóng. Chuyển động của các nguyên tử làm màu của chúng lệch đi một chút (@sec:coh-temporal). Tại một điểm trước đèn, các đoàn sóng cộng lại. Trong khoảng thời gian ngắn hơn nhiều so với một đoàn sóng, tổng là sóng sin với một biên độ và một pha. Trong thời gian dài hơn, đoàn sóng mới bắt đầu và đoàn sóng cũ kết thúc. Vì vậy pha của tổng lang thang ngẫu nhiên (@fig:coh-wave-train).

::: figure fig:coh-wave-train {fig=e3-08-wave-train width=1}
Đoàn sóng. (a) Trường của một nguyên tử: sóng sin kéo dài một thời gian rồi dừng. (b) Mô hình mô phỏng ánh sáng của đèn, không phải số liệu đo. Pha của sóng sin nhảy tới giá trị ngẫu nhiên mới vào những thời điểm ngẫu nhiên, trung bình mỗi khoảng thời gian $\tau_0$ một lần. Các chấm đánh dấu bước nhảy, và giữa chúng sóng giữ nguyên pha.
:::

## Mô hình với các bước nhảy ngẫu nhiên

Mô hình đơn giản nhất giữ cố định biên độ và tần số $\nu_0$, và cho pha $\phi$ nhảy. Vào những thời điểm ngẫu nhiên, pha nhận giá trị mới, và mọi giá trị từ 0 tới $2\pi$ có khả năng như nhau. Các bước nhảy đến độc lập, trung bình mỗi khoảng thời gian $\tau_0$ một lần. Vậy mỗi đoạn sóng ổn định là một đoàn sóng có độ dài ngẫu nhiên. @fig:coh-wave-train (b) vẽ mô hình này. Đây là mô hình của @fig:ifr-phase-jumps ở Chương 7, giờ có vẽ cả sóng.

Vân so sánh trường ở một thời điểm với trường sau đó một khoảng thời gian $\tau$. Xét giao thoa kế Michelson có hiệu đường đi $\Delta$. Ánh sáng của một nhánh rời nguồn muộn hơn ánh sáng của nhánh kia một khoảng $\tau = \Delta/c$. Hai chùm gặp nhau với độ lệch pha
$$ \delta = 2\pi\nu_0\tau + \phi(t + \tau) - \phi(t) . $$
Nếu không có bước nhảy nào giữa hai thời điểm, hai pha triệt tiêu nhau và $\delta = 2\pi\nu_0\tau$. Nếu có bước nhảy giữa chúng, $\phi(t + \tau)$ là pha ngẫu nhiên mới, và $\delta$ cũng ngẫu nhiên.

::: derivation der:coh-mean-cos (Số hạng giao thoa trung bình của mô hình)
Với pha $\phi$ nhận mọi giá trị từ 0 tới $2\pi$ với khả năng như nhau,
$$ \langle\cos(a + \phi)\rangle = \frac{1}{2\pi}\int_0^{2\pi}\cos(a + \phi)\,\mathrm{d}\phi = 0 $$
với mọi góc cố định $a$. Vậy cặp thời điểm có bước nhảy ở giữa không góp gì vào trung bình của $\cos\delta$. Các bước nhảy đến ngẫu nhiên với tốc độ $1/\tau_0$. Vậy xác suất không có bước nhảy nào trong thời gian $\tau$ là $e^{-\tau/\tau_0}$, như với sự phân rã của hạt nhân. Chỉ những cặp này được tính, và mỗi cặp cho $\cos(2\pi\nu_0\tau)$, nên
$$ \langle\cos\delta\rangle = e^{-\lvert\tau\rvert/\tau_0}\cos(2\pi\nu_0\tau) . $$ {#eq:coh-mean-cos}
:::

## Vân mờ dần

Đưa trung bình ở @eq:coh-mean-cos vào tổng của hai chùm (@eq:ifr-two-beam). Hai chùm bằng nhau có độ rọi năng lượng $I_1$ cho
$$ I = 2I_1\left[1 + e^{-\lvert\tau\rvert/\tau_0}\cos(2\pi\nu_0\tau)\right] . $$ {#eq:coh-model-fringes}
Hàm cosin tạo ra các vân, mỗi vân ứng với một chu kì $1/\nu_0$ của độ trễ, hay một bước sóng của hiệu đường đi. Hàm mũ là độ rõ của vân, $\mathcal{V} = e^{-\lvert\tau\rvert/\tau_0}$. Độ rõ bằng 1 khi hai đường đi bằng nhau, và giảm đều khi độ trễ tăng. Các vân không dừng ở một giới hạn rõ rệt. Nhưng ở độ trễ $3\tau_0$, độ rõ chỉ còn 5 phần trăm (@fig:coh-fade).

::: figure fig:coh-fade {fig=e3-08-fade width=1 interactive=coh-wave-trains}
Các vân của mô hình với các bước nhảy ngẫu nhiên, vẽ với đoàn sóng ngắn để thấy rõ vân. (a) Độ rọi năng lượng của hai chùm bằng nhau theo độ trễ $\tau$, với đoàn sóng dài trung bình $\tau_0 = 10/\nu_0$. Các vân có đường bao $1 \pm e^{-\lvert\tau\rvert/\tau_0}$. (b) Trung bình của $\cos[\phi(t + \tau) - \phi(t)]$ trong mô phỏng mô hình với $10^{4}$ cặp thời điểm, vẽ bằng chấm, so với $e^{-\lvert\tau\rvert/\tau_0}$ từ @eq:coh-mean-cos, vẽ bằng đường.
:::

Độ dài trung bình $\tau_0$ của các đoàn sóng là **thời gian kết hợp** $\tau_\mathrm{c}$ của mô hình này. Đó là độ trễ mà ở đó độ rõ đã giảm còn $1/e$. Trong thời gian này ánh sáng đi được quãng đường $c\tau_\mathrm{c}$, tức độ dài kết hợp của Chương 7. @sec:coh-temporal định nghĩa $\tau_\mathrm{c}$ cho mọi loại ánh sáng và liên hệ nó với phổ.

::: example ex:coh-sodium-trains (Đoàn sóng của đèn natri)
Va chạm trong đèn natri cắt các đoàn sóng xuống độ dài trung bình $\tau_0 = \qty{0.20}{ns}$. Trong giao thoa kế Michelson, tìm hiệu đường đi mà ở đó độ rõ giảm còn $1/e$. Tìm cả hiệu đường đi mà ở đó độ rõ giảm còn 0,10. Có bao nhiêu vân nằm trong khoảng tới hiệu đường đi thứ nhất?

*Ước lượng.* Ánh sáng đi \qty{30}{cm} trong một nanô giây, nên \qty{0.2}{ns} ứng với khoảng \qty{6}{cm}.

*Lời giải.* Độ rõ bằng $1/e$ ở $\tau = \tau_0$, tức ở hiệu đường đi $\Delta = c\tau_0 = \qty{2.998e8}{m/s} \times \qty{0.20e-9}{s} = \qty{6.0}{cm}$. Độ rõ giảm còn 0,10 ở $\tau = \tau_0\ln 10 = 2{,}30\tau_0$, tức ở $\Delta = \qty{13.8}{cm}$. Hiệu đường đi thứ nhất chứa $\Delta/\lambda = \qty{0.060}{m}/\qty{589e-9}{m} = 1{,}0 \times 10^{5}$ vân.

*Kiểm tra.* Số vân là $\nu_0\tau_0 = \qty{5.09e14}{Hz} \times \qty{0.20e-9}{s} = 1{,}0 \times 10^{5}$, bằng số dao động trong một đoàn sóng trung bình.
:::

## Hai nguồn không cùng nhịp

Hai ngọn nến là hai nguồn, và mỗi nguồn có các đoàn sóng riêng. Pha của chúng nhảy độc lập. Vậy độ lệch pha $\delta$ của ánh sáng hai nguồn tại một điểm nhận giá trị ngẫu nhiên mới khoảng mỗi thời gian kết hợp một lần. Khi đó $\langle\cos\delta\rangle = 0$ theo @der:coh-mean-cos, và các độ rọi năng lượng cộng lại. Thật ra ánh sáng của hai nguồn có tạo vân trong một khoảnh khắc. Nhưng các vân chuyển tới chỗ mới khoảng mỗi thời gian kết hợp một lần. Với hai đèn natri, thời gian này chưa tới một nanô giây, và mắt cộng hơn $10^{8}$ hình vân trong một phần hai mươi giây (@fig:coh-two-sources). Ánh sáng nến chỉ giữ pha trong vài femtô giây, nên các vân của nó còn chuyển chỗ thường xuyên hơn nhiều.

::: figure fig:coh-two-sources {fig=e3-08-two-sources width=1}
Mô hình mô phỏng ánh sáng của hai nguồn độc lập trên màn, không phải số liệu đo. (a) Độ rọi năng lượng trên màn ở ba thời điểm, cách nhau một thời gian kết hợp: các vân cùng khoảng vân ở ba chỗ ngẫu nhiên. (b) Trung bình trong 1000 thời gian kết hợp: các vân biến mất, và mọi chỗ trên màn đều có tổng $I_1 + I_2$.
:::

Hai laser giữ pha lâu hơn nhiều, tới một micrô giây hoặc hơn, nhưng không có hai laser nào cùng tần số. Nếu tần số của chúng chênh nhau $\Delta\nu$, độ lệch pha của chúng quay một vòng trong thời gian $1/\Delta\nu$. Các vân của chúng trượt ngang màn với nhịp đó. Năm 1963, Magyar và Mandel cho chùm tia của hai laser hồng ngọc độc lập cắt nhau. Họ ghi được vân trong thời gian đủ ngắn để bắt được chúng [@magyar1963]. Vậy ánh sáng của hai nguồn có giao thoa. Muốn có vân ổn định cần tách một nguồn thành hai chùm, với hai đường đi bằng nhau trong phạm vi khoảng một độ dài kết hợp.

::: check chk:coh-wave-trains
1. Đoàn sóng ánh sáng đỏ \qty{650}{nm} kéo dài \qty{1.0}{ps}. Đoàn sóng dài bao nhiêu, và chứa bao nhiêu bước sóng?
2. Trong mô hình với các bước nhảy ngẫu nhiên, độ rõ ở độ trễ $2\tau_0$ là bao nhiêu?
3. Vì sao trung bình của $\cos\delta$ theo pha ngẫu nhiên bằng không, dù phần cố định của $\delta$ là bao nhiêu?
4. Hai laser chênh nhau \qty{1.0}{MHz} về tần số. Các vân của chúng đứng yên ở một chỗ trong bao lâu?
:::
