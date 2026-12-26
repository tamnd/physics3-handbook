---
title: Tóm tắt
source: content/E3-optics/08-coherence/summary.md
source_hash: "e5269aa8"
translator: agent
reviewed_by: ""
---

- Nguyên tử phát ánh sáng dưới dạng đoàn sóng, tức sóng sin có một pha và kéo dài trong một khoảng thời gian. Ánh sáng vàng của một nguyên tử natri kéo dài khoảng \qty{16}{ns} và tạo ra đoàn sóng dài khoảng \qty{5}{m}. Va chạm trong đèn làm các đoàn sóng ngắn đi.
- Ánh sáng của ngọn đèn là tổng của rất nhiều đoàn sóng. Pha của ánh sáng giữ ổn định một lúc rồi nhảy ngẫu nhiên. Trong mô hình đơn giản nhất, trung bình mỗi khoảng thời gian $\tau_0$ có một bước nhảy.
- Trung bình của $\cos(a + \phi)$ theo pha ngẫu nhiên phân bố đều $\phi$ bằng 0. Vậy hai nguồn độc lập tạo ra các vân chuyển chỗ khoảng mỗi thời gian kết hợp một lần, và mắt chỉ thấy tổng $I_1 + I_2$. Hai laser tạo ra các vân trượt đi với tần số bằng hiệu hai tần số của chúng. Chỉ máy ảnh nhanh mới ghi được các vân này.
- Trong giao thoa kế Michelson, độ trễ $\tau$ giữa hai chùm quyết định các vân. Mô hình với các bước nhảy ngẫu nhiên cho $I = 2I_1[1 + e^{-\lvert\tau\rvert/\tau_0}\cos(2\pi\nu_0\tau)]$, với độ rõ của vân $e^{-\lvert\tau\rvert/\tau_0}$.
- Độ kết hợp $\lvert\gamma(\tau)\rvert$, từ 0 tới 1, đo mức ánh sáng giữ nhịp với chính nó qua độ trễ $\tau$. Độ rõ của vân là $\mathcal{V} = 2\sqrt{I_1I_2}\,\lvert\gamma\rvert/(I_1 + I_2)$, và $\mathcal{V} = \lvert\gamma\rvert$ với hai chùm bằng nhau.
- Mỗi màu của phổ tạo ra vân riêng, và các độ rọi năng lượng của chúng cộng lại. Phổ phẳng có độ rộng $\Delta\nu$ cho $\lvert\gamma\rvert = \lvert\sin(\pi\Delta\nu\,\tau)/(\pi\Delta\nu\,\tau)\rvert$, với điểm không đầu tiên ở $\tau = 1/\Delta\nu$.
- Thời gian kết hợp là $\tau_\mathrm{c} = \int\lvert\gamma\rvert^2\,\mathrm{d}\tau$, và độ dài kết hợp là $\ell_\mathrm{c} = c\tau_\mathrm{c}$. Phổ phẳng có đúng $\tau_\mathrm{c} = 1/\Delta\nu$ và $\ell_\mathrm{c} = \lambda^2/\Delta\lambda$. Phổ dạng Gauss có $0{,}664/\Delta\nu$, còn phổ dạng Lorentz có $0{,}318/\Delta\nu$.
- Ánh sáng Mặt Trời có độ dài kết hợp khoảng \qty{1}{\micro m}, và LED đỏ khoảng \qty{20}{\micro m}. Bút laser có khoảng \qty{1}{mm}, và laser đơn mode có hàng trăm mét. Kính lọc lục rộng \qty{10}{nm} làm ánh sáng trắng kết hợp trên \qty{28}{\micro m}.
- Ở chỗ hai đường đi bằng nhau, mọi màu đều có vân sáng. Vậy ánh sáng trắng cho vân trung tâm màu trắng với vài vân có màu bên cạnh. Vân ánh sáng trắng này đánh dấu chỗ hai đường đi bằng nhau với sai lệch nhỏ hơn một micrômét.
- Giao thoa đồ $I(x)$ theo hiệu đường đi $x$ chứa phổ $s(\sigma)$, theo số sóng $\sigma = 1/\lambda$. Phần thay đổi là biến đổi cosin của $s$. Biến đổi Fourier trả lại phổ. Theo định lí Wiener-Khinchin, độ kết hợp và phổ là một cặp biến đổi Fourier.
- Hai vạch bằng nhau cho các vân có độ rõ $\lvert\cos(\pi\Delta\sigma\,x)\rvert$. Vạch kép natri có $\Delta\sigma = \qty{17.19}{cm^{-1}}$. Vậy các vân biến mất lần đầu ở hiệu đường đi \qty{0.291}{mm}, và mỗi phách chứa 987 vân.
- Michelson đọc dạng của các vạch phổ từ độ rõ của các vân của chúng. Máy quang phổ hồng ngoại biến đổi Fourier ghi toàn bộ giao thoa đồ. Lần quét tới $x_\mathrm{max}$ phân giải được các vạch cách nhau tới $\Delta\sigma \approx 1/x_\mathrm{max}$. Các mẫu phải lấy ít nhất hai lần trong mỗi vân của bước sóng ngắn nhất.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\tau_0$ | thời gian trung bình giữa các bước nhảy pha của mô hình | @sec:coh-wave-trains |
| $\nu_0$ | tần số trung bình của ánh sáng | @sec:coh-wave-trains |
| $\phi$ | pha của ánh sáng của một nguồn | @sec:coh-wave-trains |
| $\tau$ | độ trễ của chùm này so với chùm kia | @sec:coh-wave-trains |
| $\Delta$ | hiệu đường đi của hai nhánh | @sec:coh-wave-trains |
| $\delta$ | độ lệch pha của hai chùm | @sec:coh-wave-trains |
| $\mathcal{V}$ | độ rõ của vân | @sec:coh-wave-trains |
| $\tau_\mathrm{c}$ | thời gian kết hợp | @sec:coh-wave-trains |
| $\gamma$ | độ kết hợp, dưới dạng $\lvert\gamma(\tau)\rvert$ | @sec:coh-temporal |
| $s$ | phổ, tức phần công suất trên mỗi đơn vị tần số hoặc số sóng, có diện tích 1 | @sec:coh-temporal |
| $\Delta\nu$ | độ rộng của phổ tại nửa chiều cao, theo tần số | @sec:coh-temporal |
| $\ell_\mathrm{c}$ | độ dài kết hợp | @sec:coh-temporal |
| $\Delta\lambda$ | độ rộng của phổ theo bước sóng | @sec:coh-temporal |
| $\sigma$ | số sóng $1/\lambda$ | @sec:coh-fourier-spectroscopy |
| $x$ | hiệu đường đi trong giao thoa kế Michelson, $c\tau$ | @sec:coh-fourier-spectroscopy |
| $F$ | phần của giao thoa đồ thay đổi theo $x$ | @sec:coh-fourier-spectroscopy |
| $\bar\sigma$ | số sóng trung bình của hai vạch | @sec:coh-fourier-spectroscopy |
| $\Delta\sigma$ | khoảng cách giữa hai vạch theo số sóng; độ phân giải của máy quang phổ | @sec:coh-fourier-spectroscopy |
| $x_\mathrm{max}$ | hiệu đường đi lớn nhất của một lần quét | @sec:coh-fourier-spectroscopy |
