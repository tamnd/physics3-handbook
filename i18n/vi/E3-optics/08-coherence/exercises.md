---
title: Bài tập
source: content/E3-optics/08-coherence/exercises.md
source_hash: "32d73771"
translator: agent
reviewed_by: ""
---

## Đoàn sóng

::: exercise exr:coh-trains-count {level=1 kind=computation}
(a) Nguyên tử thủy ngân phát ánh sáng lục \qty{546.1}{nm} trong \qty{10}{ns}. Tìm độ dài của đoàn sóng và số dao động của trường trong đoàn sóng. (b) Trong đèn áp suất cao, va chạm làm các đoàn sóng ngắn còn \qty{1.0}{ps}. Tìm lại độ dài của đoàn sóng và số dao động.
:::

::: exercise exr:coh-mean-cos-proof {level=2 kind=derivation}
(a) Cho $\phi$ nhận mọi giá trị từ 0 tới $2\pi$ với xác suất như nhau. Chứng tỏ rằng $\langle\cos(a + \phi)\rangle = 0$ với mọi góc cố định $a$. (b) Hai nguồn có các pha độc lập $\phi_1$ và $\phi_2$. Mỗi pha nhận mọi giá trị từ 0 tới $2\pi$ với xác suất như nhau. Chứng tỏ rằng $\langle\cos(\phi_1 - \phi_2)\rangle = 0$. (c) Giả sử thay vào đó độ lệch pha của hai nguồn chỉ lang thang từ $-\pi/2$ tới $\pi/2$, với xác suất như nhau. Tìm $\langle\cos\delta\rangle$, và độ rõ của vân của hai chùm bằng nhau.
:::

::: exercise exr:coh-jump-chance {level=2 kind=derivation}
Trong mô hình với các bước nhảy ngẫu nhiên, xác suất có một bước nhảy trong khoảng thời gian ngắn bất kì $\mathrm{d}t$ là $\mathrm{d}t/\tau_0$. Xác suất này độc lập với mọi thời điểm khác. (a) Chia độ trễ $\tau$ thành $n$ bước bằng nhau. Chứng tỏ rằng xác suất không có bước nhảy nào trong $\tau$ tiến tới $e^{-\tau/\tau_0}$ khi $n$ tăng. (b) Tìm độ trễ mà ở đó độ rõ của vân ở @eq:coh-model-fringes bằng 0,50. (c) Tìm thời gian trung bình giữa các bước nhảy.
:::

::: exercise exr:coh-two-lasers {level=3 kind=context}
Hai laser heli-neon, mỗi laser chạy trên một mode với vạch rộng \qty{1}{MHz}. Tần số của chúng chênh nhau \qty{10}{MHz}. Hai chùm cắt nhau dưới góc nhỏ trên cảm biến của máy ảnh nhanh. (a) Các vân trượt đi một khoảng vân bao lâu một lần? (b) Máy ảnh cộng ánh sáng trong thời gian $T$. Chứng tỏ rằng các vân ghi được có độ rõ $\lvert\sin(\pi\Delta\nu T)/(\pi\Delta\nu T)\rvert$, với hai chùm bằng nhau có pha ổn định. (c) Tìm $T$ dài nhất cho độ rõ 0,90. Pha của mỗi laser có ổn định trong thời gian này không?
:::

## Tính kết hợp theo thời gian

::: exercise exr:coh-flat-tau {level=2 kind=derivation}
(a) Dùng $\int_{-\infty}^{\infty}(\sin^2 u/u^2)\,\mathrm{d}u = \pi$ để chứng tỏ từ @eq:coh-tau-c rằng phổ phẳng có độ rộng $\Delta\nu$ có $\tau_\mathrm{c} = 1/\Delta\nu$. (b) Chứng tỏ rằng mô hình với các bước nhảy ngẫu nhiên có $\tau_\mathrm{c} = \tau_0$. (c) Phổ dạng Lorentz có độ rộng $\Delta\nu$ có $\lvert\gamma\rvert = e^{-\pi\Delta\nu\lvert\tau\rvert}$. Tìm $\tau_\mathrm{c}$, và độ rộng phổ của mô hình với các bước nhảy ngẫu nhiên.
:::

::: exercise exr:coh-led-sources {level=1 kind=computation}
Dùng @eq:coh-length, trừ khi vạch có dạng Lorentz. Tìm độ dài kết hợp của mỗi nguồn. (a) LED lục ở \qty{525}{nm}, rộng \qty{35}{nm}. (b) Điốt laser tím ở \qty{405}{nm}, rộng \qty{1.0}{nm}. (c) Một vạch của đèn natri, dạng Lorentz rộng \qty{1.6}{GHz}. (d) Cho biết độ rộng của vạch ở câu (c) theo nanômét.
:::

::: exercise exr:coh-visibility-arms {level=2 kind=computation}
(a) Bản chia chùm không mất mát phản xạ phần $R$ của công suất và cho qua $T = 1 - R$. Chứng tỏ rằng hai chùm của giao thoa kế Michelson tới màn với cùng độ rọi năng lượng, dù $R$ bằng bao nhiêu. (b) Gương bám bụi trong một nhánh chỉ phản xạ một nửa ánh sáng. Tìm thừa số $2\sqrt{I_1I_2}/(I_1 + I_2)$. (c) Giao thoa kế Michelson này được chiếu bằng LED đỏ ở @ex:coh-red-led, coi như phổ phẳng. Tìm độ rõ của vân ở hiệu đường đi \qty{10}{\micro m}.
:::

::: exercise exr:coh-oct {level=3 kind=context}
Chụp cắt lớp kết hợp quang học chụp ảnh các lớp của mắt. Giao thoa kế Michelson gửi một chùm vào mắt và chùm kia tới gương chuyển động. Vân chỉ xuất hiện khi gương khớp với độ sâu của một lớp trong phạm vi độ dài kết hợp. Nguồn là điốt ở \qty{840}{nm} có phổ dạng Gauss rộng \qty{50}{nm}. (a) Chứng tỏ rằng phổ dạng Gauss cho $\lvert\gamma\rvert = 1/2$ ở hiệu đường đi $(2\ln 2/\pi)\,\lambda^2/\Delta\lambda$. (b) Đường bao của các vân có nửa chiều cao ở chỗ gương đã dịch chuyển một nửa hiệu đường đi này, về mỗi phía. Vậy bề rộng toàn phần của đường bao theo vị trí gương bằng hiệu đường đi ở câu (a). Tìm bề rộng này, tức độ phân giải theo độ sâu trong không khí. (c) Tìm độ phân giải theo độ sâu trong mắt, với $n = 1{,}38$. (d) Vì sao laser không dùng được ở đây?
:::

## Phổ từ vân

::: exercise exr:coh-doublet-sum {level=2 kind=derivation}
(a) Đưa hai vạch bằng nhau có số sóng $\sigma_1$ và $\sigma_2$ vào @eq:coh-interferogram. Dùng $\cos A + \cos B = 2\cos\frac{A + B}{2}\cos\frac{A - B}{2}$ để suy ra @eq:coh-doublet. (b) Hai vạch có cường độ $a$ và $b$, với $a + b = 1$. Chứng tỏ rằng độ rõ của vân dao động giữa 1 và $\lvert a - b\rvert$. (c) Độ rõ của vân của một vạch kép dao động giữa 1 và 0,20. Tìm tỉ số cường độ của hai vạch.
:::

::: exercise exr:coh-mercury-yellow {level=1 kind=computation}
Đèn thủy ngân có hai vạch vàng, ở \qty{576.960}{nm} và \qty{579.066}{nm}. Kính lọc vàng chỉ cho qua hai vạch này. (a) Tìm $\Delta\sigma$. (b) Tìm hiệu đường đi mà ở đó các vân biến mất lần đầu. Tìm quãng gương dịch chuyển từ điểm không này sang điểm không kế tiếp. (c) Một phách chứa bao nhiêu vân?
:::

::: exercise exr:coh-ftir-co {level=2 kind=computation}
Khí cacbon monoxit hấp thụ ánh sáng hồng ngoại gần \qty{2143}{cm^{-1}} trong một dãy vạch cách nhau khoảng \qty{3.8}{cm^{-1}}. (a) Hiệu đường đi của FTIR phải đạt tới bao xa để phân giải các vạch, và gương dịch chuyển bao xa? (b) Lần quét tới hiệu đường đi \qty{0.10}{cm} cho thấy gì? (c) Lần quét ở câu (a) lấy bao nhiêu mẫu theo các vân của laser heli-neon ở \qty{632.8}{nm}?
:::

::: exercise exr:coh-cadmium {level=3 kind=derivation}
Độ rõ của các vân của vạch đỏ của đèn cadmi nóng, ở \qty{643.8}{nm}, giảm trơn theo hiệu đường đi, không có điểm không nào. Độ rõ bằng 0,50 ở hiệu đường đi \qty{4.0}{cm}. Coi vạch có dạng Gauss. (a) Tìm độ rộng $\Delta\sigma$ của vạch, và độ rộng $\Delta\lambda$ của vạch theo nanômét. (b) Tìm thời gian kết hợp và độ dài kết hợp từ @tbl:coh-tau-c. (c) Vì sao việc giảm trơn không có điểm không cho Michelson biết rằng đây là một vạch đơn?
:::
