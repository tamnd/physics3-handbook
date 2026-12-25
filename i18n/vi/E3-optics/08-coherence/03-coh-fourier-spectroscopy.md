---
title: Phổ từ vân
source: content/E3-optics/08-coherence/03-coh-fourier-spectroscopy.md
source_hash: "0f22d1d2"
translator: agent
reviewed_by: ""
---

@sec:coh-temporal đi từ phổ tới vân. Ta có thể đi ngược lại, đọc phổ của nguồn từ các vân mà nó tạo ra không? Năm 1891 Michelson đã làm điều này, với mắt làm đầu thu [@michelson1892]. Ngày nay mọi phòng thí nghiệm hóa học làm việc đó bằng máy quang phổ hồng ngoại. Mục này cho thấy các vân chứa phổ như thế nào, và cách lấy phổ ra.

## Vân như một phép biến đổi

Trong phổ học, màu thường được cho bằng số sóng $\sigma = 1/\lambda$, tức số bước sóng trong một đơn vị độ dài. Khi đó hiệu đường đi $x = c\tau$ của giao thoa kế Michelson đóng vai độ trễ. Màu có số sóng $\sigma$ tạo ra vân $1 + \cos(2\pi\sigma x)$, mỗi vân ứng với $1/\sigma$ đường đi. Với phổ $s(\sigma)$ có diện tích 1, @eq:coh-many-colours trở thành
$$ I(x) = 2I_1\int_0^\infty s(\sigma)\left[1 + \cos(2\pi\sigma x)\right]\mathrm{d}\sigma . $$ {#eq:coh-interferogram}
Bản ghi $I$ theo $x$ là giao thoa đồ. Phần thay đổi theo $x$ bằng $2I_1$ nhân biến đổi cosin của phổ (F4).

Phép biến đổi này có phép biến đổi ngược, nên giao thoa đồ xác định phổ. Trừ đi giá trị trung bình $2I_1$ và gọi phần còn lại là $F(x)$. Khi đó
$$ s(\sigma) = \frac{2}{I_1}\int_0^\infty F(x)\cos(2\pi\sigma x)\,\mathrm{d}x . $$ {#eq:coh-inverse}
Đây là **phổ học biến đổi Fourier**: ghi vân theo hiệu đường đi, rồi tính ra phổ. Theo ngôn ngữ của @sec:coh-temporal, độ kết hợp $\gamma$ và phổ $s$ là một cặp biến đổi Fourier. Kết quả này là định lí Wiener-Khinchin.

## Phách của vạch kép natri

Ánh sáng vàng của đèn natri gồm hai vạch, ở \qty{588.995}{nm} và \qty{589.592}{nm} [@kramida2026]. Mỗi vạch tạo ra vân riêng, và hai hệ vân dần dần lệch nhịp nhau. Với hai vạch bằng nhau có số sóng $\sigma_1$ và $\sigma_2$, @eq:coh-interferogram cho
$$ I(x) = 2I_1\left[1 + \cos(\pi\Delta\sigma\,x)\cos(2\pi\bar\sigma x)\right] , $$ {#eq:coh-doublet}
với giá trị trung bình $\bar\sigma = (\sigma_1 + \sigma_2)/2$ và khoảng cách $\Delta\sigma = \sigma_1 - \sigma_2$ (@exr:coh-doublet-sum). Hàm cosin nhanh tạo ra các vân. Hàm cosin chậm là đường bao, nên độ rõ là $\mathcal{V} = \lvert\cos(\pi\Delta\sigma\,x)\rvert$. Các vân mờ đi, biến mất rồi trở lại, như phách của hai nốt nhạc theo thời gian (@fig:coh-doublet).

::: figure fig:coh-doublet {fig=e3-08-doublet width=1}
Vân của vạch kép natri trong giao thoa kế Michelson, tính từ hai bước sóng cho hai vạch bằng nhau. (a) Độ rọi năng lượng theo hiệu đường đi trên quãng \qty{1.5}{mm}. Các vân quá sít để vẽ từng vân, nên phần tô bóng cho thấy đường bao $1 \pm \lvert\cos(\pi\Delta\sigma\,x)\rvert$ của chúng. (b) Các vân gần điểm không thứ nhất ở \qty{0.291}{mm}, vẽ từng vân.
:::

::: example ex:coh-sodium-beats (Chu kì phách của natri)
Tìm hiệu đường đi mà ở đó vân của vạch kép natri biến mất lần đầu. Tìm cả độ dịch của gương giữa hai điểm không, và số vân trong một phách.

*Ước lượng.* Hai vạch cách nhau \qty{0.6}{nm} ở \qty{589}{nm}, tức một phần nghìn. Vậy một phách chứa khoảng 1000 vân, cỡ \qty{0.6}{mm} đường đi.

*Lời giải.* Các số sóng là $\sigma_1 = 1/\qty{588.995}{nm} = \qty{16978.07}{cm^{-1}}$ và $\sigma_2 = 1/\qty{589.592}{nm} = \qty{16960.88}{cm^{-1}}$. Vậy $\Delta\sigma = \qty{17.19}{cm^{-1}}$. Độ rõ $\lvert\cos(\pi\Delta\sigma\,x)\rvert$ bằng 0 lần đầu ở $x = 1/(2\Delta\sigma) = \qty{0.0291}{cm} = \qty{0.291}{mm}$. Các điểm không lặp lại sau mỗi $1/\Delta\sigma = \qty{0.582}{mm}$ đường đi. Gương dịch một nửa quãng này, \qty{0.291}{mm}, giữa hai điểm không. Một phách chứa $\bar\sigma/\Delta\sigma = 16969{,}5/17{,}19 = 987$ vân.

*Kiểm tra.* Số vân là $\bar\lambda/\Delta\lambda = 589{,}29/0{,}597 = 987$, như phần ước lượng đã nói.
:::

Vậy chỉ với bàn tay trên vít của giao thoa kế Michelson và đèn natri, ta đo được khoảng cách của vạch kép tới một phần nghìn. Michelson còn đi xa hơn. Ông ước lượng bằng mắt độ rõ của vân của nhiều vạch theo hiệu đường đi. Từ các đường cong này ông suy ra dạng của các vạch [@michelson1892]. Một số vạch hóa ra là vạch kép hoặc nhóm vạch quá sát nhau, không lăng kính nào thời đó tách được. Vạch đỏ của cadmi cho đường cong trơn không có điểm không, gần với đường cong của một vạch đơn. Về sau Michelson chọn vạch này làm chuẩn độ dài của mình.

## Máy quang phổ hồng ngoại

Michelson chỉ thấy được độ rõ, tức độ lớn của đường bao. Đầu thu và máy tính ghi cả giao thoa đồ, rồi @eq:coh-inverse cho ra phổ. Đây là cách máy quang phổ hồng ngoại hiện đại hoạt động. Máy này thường được gọi là FTIR, viết tắt của Fourier transform infrared, tức hồng ngoại biến đổi Fourier (@fig:coh-ftir).

::: figure fig:coh-ftir {fig=e3-08-ftir width=1}
Sơ đồ máy quang phổ hồng ngoại biến đổi Fourier. Ánh sáng từ nguồn nóng đi qua giao thoa kế Michelson có một gương di động, rồi qua mẫu, và tới đầu thu. Một laser nhỏ dùng chung giao thoa kế, và các vân laser đánh dấu vị trí của gương. Máy tính biến giao thoa đồ thành phổ.
:::

Máy quang phổ loại này cần ba điều.

- **Quét dài.** Lần quét dừng ở hiệu đường đi lớn nhất $x_\mathrm{max}$. Khi đó hai vạch cách nhau $\Delta\sigma$ chỉ cho thấy phách đầu tiên nếu $x_\mathrm{max}$ đạt khoảng $1/\Delta\sigma$. Vậy dụng cụ phân giải được các vạch cách nhau tới $\Delta\sigma \approx 1/x_\mathrm{max}$.
- **Bước nhỏ.** Bản ghi phải có ít nhất hai mẫu trong mỗi vân của bước sóng ngắn nhất. Vân của laser heli-neon \qty{632.8}{nm} cho một mẫu sau mỗi \qty{0.633}{\micro m} đường đi. Cách này dùng được cho ánh sáng hồng ngoại có bước sóng không ngắn hơn \qty{1.27}{\micro m}.
- **Nguồn ổn định.** Giao thoa đồ chứa mọi bước sóng cùng lúc. Vì vậy nguồn thay đổi trong lúc quét sẽ đưa các chi tiết giả vào toàn bộ phổ.

Đổi lại, đầu thu nhận mọi bước sóng trong suốt lần quét. Ánh sáng cũng đi qua lỗ tròn rộng chứ không phải khe hẹp. Vì vậy FTIR thu được nhiều ánh sáng hơn máy dùng cách tử có cùng độ phân giải. Với cùng thời gian, phổ thu được ít nhiễu hơn. @fig:coh-interferogram cho thấy quá trình này với phổ mô phỏng gồm hai dải.

::: figure fig:coh-interferogram {fig=e3-08-interferogram width=1}
Ví dụ mô phỏng về phổ học biến đổi Fourier, không phải số liệu đo. (a) Giao thoa đồ từ phổ gồm hai dải, có nhiễu: cụm dao động mạnh ở chỗ hai đường đi bằng nhau, gợn nhỏ ở hai bên. (b) Phổ tính từ giao thoa đồ bằng @eq:coh-inverse, vẽ bằng đường, so với phổ đã tạo ra nó, vẽ bằng vùng tô bóng. Lần quét ngắn hơn cho các dải rộng hơn.
:::

::: example ex:coh-ftir-scan (Gương dịch bao xa)
FTIR phải phân giải các vạch cách nhau \qty{0.50}{cm^{-1}}, từ \qty{400}{cm^{-1}} tới \qty{4000}{cm^{-1}}. Tìm hiệu đường đi lớn nhất, độ dịch của gương, và số mẫu của vân laser.

*Ước lượng.* Độ phân giải nửa sóng trên mỗi xentimét cần khoảng \qty{2}{cm} đường đi.

*Lời giải.* Hiệu đường đi phải đạt $x_\mathrm{max} = 1/\Delta\sigma = 1/\qty{0.50}{cm^{-1}} = \qty{2.0}{cm}$. Hiệu đường đi bằng hai lần độ dịch của gương, nên gương dịch \qty{1.0}{cm}. Bước sóng ngắn nhất là $1/\qty{4000}{cm^{-1}} = \qty{2.5}{\micro m}$. Các mẫu cách nhau \qty{0.633}{\micro m} đặt khoảng bốn mẫu vào mỗi vân của bước sóng này. Lần quét chứa $\qty{2.0e-2}{m}/\qty{0.633e-6}{m} = 3{,}2 \times 10^{4}$ mẫu.

*Kiểm tra.* Phổ từ 0 tới số sóng lớn nhất mà các mẫu có thể chứa, $1/(2 \times \qty{0.633}{\micro m}) = \qty{7900}{cm^{-1}}$, có $7900/0{,}50 \approx 1{,}6 \times 10^{4}$ điểm, mỗi điểm rộng $\Delta\sigma$. Số này bằng một nửa số mẫu, đúng như biến đổi cosin của các mẫu thực cho.
:::

::: check chk:coh-fourier
1. Nguồn có hai vạch bằng nhau cách nhau \qty{0.10}{nm} ở \qty{500}{nm}. Các vân biến mất lần đầu ở hiệu đường đi nào?
2. Các vân của một đèn giữ nguyên độ rõ tới hiệu đường đi \qty{5}{cm}, rồi mờ dần. Điều này cho biết gì về phổ của đèn?
3. FTIR quét tới hiệu đường đi \qty{0.25}{cm}. Khoảng cách nhỏ nhất giữa hai vạch mà nó phân giải được là bao nhiêu?
4. Vì sao FTIR cần ít nhất hai mẫu trong mỗi vân của bước sóng ngắn nhất?
:::
