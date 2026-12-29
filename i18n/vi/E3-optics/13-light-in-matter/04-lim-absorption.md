---
title: Sự hấp thụ
source: content/E3-optics/13-light-in-matter/04-lim-absorption.md
source_hash: "99a5a407"
translator: agent
reviewed_by: ""
---

Thủy tinh trong suốt trong vùng nhìn thấy vì các cộng hưởng của nó nằm ở xa. Một chất có dải hấp thụ gần vùng nhìn thấy sẽ lấy đi một số màu của ánh sáng trắng và cho các màu còn lại đi qua. Ánh sáng tắt nhanh đến mức nào trong một chất như vậy, và vì sao một hồ nước sạch và sâu lại có màu xanh lam?

## Định luật Beer và Lambert

@sec:lim-resonance đã tìm ra rằng độ rọi năng lượng trong vật hấp thụ giảm theo $\mathrm{e}^{-\alpha_\mathrm{a}z}$, với $\alpha_\mathrm{a} = 4\pi\kappa/\lambda$ (@eq:lim-alpha). Một bức tranh gồm các hạt hấp thụ riêng rẽ cho cùng định luật đó, và nó gắn $\alpha_\mathrm{a}$ với số hạt hấp thụ.

::: derivation der:lim-beer (Ánh sáng qua một lớp hạt hấp thụ)
Một chùm sáng tiết diện $S$ đi qua một chất có $N$ hạt hấp thụ trong một đơn vị thể tích. Mỗi hạt hấp thụ lấy ánh sáng chiếu vào một diện tích $\sigma$, tiết diện hấp thụ của nó. Một lớp mỏng dày $\mathrm{d}z$ chứa $NS\,\mathrm{d}z$ hạt hấp thụ. Nếu lớp đủ mỏng, các hạt không che khuất nhau, nên cùng nhau chúng chắn một diện tích $N\sigma S\,\mathrm{d}z$. Phần ánh sáng mà lớp lấy đi bằng diện tích này chia cho $S$:
$$ \frac{\mathrm{d}I}{I} = -N\sigma\,\mathrm{d}z . $$
Mỗi lớp lấy đi cùng một phần của ánh sáng tới được nó. Lấy tích phân từ mặt vật, nơi $I = I_0$, tới độ sâu $z$:
$$ I(z) = I_0\,\mathrm{e}^{-\alpha_\mathrm{a}z} , \qquad \alpha_\mathrm{a} = N\sigma . $$ {#eq:lim-beer}
:::

Đây là **định luật Beer-Lambert**. Năm 1760, Lambert phát biểu rằng các lớp bằng nhau lấy đi những phần ánh sáng bằng nhau [@lambert1760]. Năm 1852, Beer đo ánh sáng đỏ tắt dần trong các dung dịch có màu, và thấy rằng sự hấp thụ tăng theo lượng thuốc nhuộm [@beer1852]. Trong @eq:lim-beer có cả hai: độ dày trong $z$, và lượng chất hấp thụ trong $N$.

Các nhà hóa học thường dùng độ hấp thụ $A_{10} = \log_{10}(I_0/I)$. Theo @eq:lim-beer, $A_{10} = \alpha_\mathrm{a}z/\ln 10 = 0{,}434\,\alpha_\mathrm{a}z$. Độ hấp thụ bằng 1 cho đi qua một phần mười ánh sáng, và bằng 2 cho đi qua một phần trăm. Với thuốc nhuộm trong dung dịch, họ viết $A_{10} = \varepsilon_\mathrm{m}c\ell$, với nồng độ $c$, quãng đường $\ell$ và hệ số hấp thụ mol $\varepsilon_\mathrm{m}$.

Phép dẫn cho thấy khi nào định luật đúng.

- Các hạt hấp thụ phải tác động độc lập với nhau. Một chùm sáng mạnh có thể đưa nhiều hạt hấp thụ lên mức trên của chúng đến mức số hạt còn lại để hấp thụ ít đi, và khi đó $\alpha_\mathrm{a}$ giảm khi $I$ tăng.
- Ánh sáng bị tán xạ ra khỏi chùm cũng bị mất khỏi chùm. Trong một chất đục, như sữa, cùng định luật đó vẫn đúng với một hệ số suy giảm gộp cả hấp thụ và tán xạ, như trong B1 (@eq:col-extinction).
- Định luật mô tả ánh sáng bên trong vật. Mỗi mặt của một tấm vật còn phản xạ vài phần trăm (@eq:frs-normal-rt). Bảng thông số cho độ truyền qua nội, không tính các phản xạ.

## Thủy tinh trong vùng tử ngoại

Mép tử ngoại của thủy tinh tuân theo @eq:lim-beer. SCHOTT cho độ truyền qua nội bằng 0,30 ở \qty{300}{nm} với một tấm N-BK7 dày \qty{10}{mm} [@schott2014nbk7]. Độ dày $z$ cho đi qua $0{,}30^{z/(10\,\mathrm{mm})}$. Một thấu kính dày \qty{2}{mm} cho đi qua $0{,}30^{0{,}2} = 0{,}79$, và một lăng kính dày \qty{25}{mm} cho đi qua $0{,}30^{2{,}5} = 0{,}049$. Vậy một thấu kính mỏng bằng thủy tinh crown để một phần ánh sáng tử ngoại đi qua, còn một thấu kính dày thì chặn nó. Hệ số hấp thụ là $\alpha_\mathrm{a} = -\ln(0{,}30)/\qty{10}{mm} = \qty{120}{m^{-1}}$. Theo @eq:lim-alpha, $\kappa = \alpha_\mathrm{a}\lambda/(4\pi) = 2{,}9 \times 10^{-6}$. Ngay cả ở nơi thủy tinh hấp thụ mạnh đối với người làm thấu kính, $\kappa$ vẫn rất nhỏ so với $n = 1{,}55$.

## Màu của nước

Nước tinh khiết hấp thụ một ít ở đầu đỏ của vùng nhìn thấy. Pope và Fry đo sự hấp thụ của nó từ \qty{380}{nm} đến \qty{700}{nm} trong một hốc có thành trắng, nơi ánh sáng tán xạ không bị mất [@pope1997]. Hệ số của họ nhỏ nhất, \qty{0.0044}{m^{-1}}, ở \qty{417.5}{nm}. Nó bằng $\qty{0.0092}{m^{-1}}$ ở \qty{450}{nm}, \qty{0.34}{m^{-1}} ở \qty{650}{nm} và \qty{0.62}{m^{-1}} ở \qty{700}{nm} (@fig:lim-water).

::: example ex:lim-water-red (Lớp nước làm ánh sáng đỏ giảm một nửa)
Nước tinh khiết có $\alpha_\mathrm{a} = \qty{0.624}{m^{-1}}$ ở \qty{700}{nm} và \qty{0.0092}{m^{-1}} ở \qty{450}{nm} [@pope1997]. Lớp nước sâu bao nhiêu thì làm ánh sáng đỏ \qty{700}{nm} giảm một nửa, và sâu bao nhiêu thì làm ánh sáng lam \qty{450}{nm} giảm một nửa? Một bể bơi sâu \qty{2}{m} có đáy trắng. Phần nào của mỗi màu trở lại được mặt nước?

*Ước lượng.* Với \qty{0.6}{m^{-1}}, một mét nước lấy đi khoảng một nửa ánh sáng đỏ.

*Lời giải.* Theo @eq:lim-beer, độ rọi năng lượng giảm một nửa ở nơi $\alpha_\mathrm{a}z = \ln 2$. Với ánh sáng đỏ,
$$ z_{1/2} = \frac{\ln 2}{\qty{0.624}{m^{-1}}} = \qty{1.11}{m} . $$
Với ánh sáng lam, $z_{1/2} = 0{,}693/\qty{0.0092}{m^{-1}} = \qty{75}{m}$. Ánh sáng mà đáy bể gửi trở lại đã đi xuống rồi đi lên, tổng cộng \qty{4}{m}. Của ánh sáng đỏ, $\mathrm{e}^{-0{,}624 \times 4} = 0{,}082$ trở lại, và của ánh sáng lam, $\mathrm{e}^{-0{,}0092 \times 4} = 0{,}964$.

*Kiểm tra.* Bể trả lại lượng ánh sáng lam gấp mười hai lần ánh sáng đỏ, nên đáy bể trông có màu xanh lục lam. Một cốc nước chỉ sâu \qty{0.1}{m}, và nó cho đi qua \qty{94}{\%} ánh sáng đỏ. Nước trông trong suốt trong cốc và xanh lam trong một bể sâu.
:::

Tiết diện cho thấy sự hấp thụ này yếu đến mức nào. Một mét khối nước chứa $N = 3{,}34 \times 10^{28}$ phân tử. Ở \qty{700}{nm}, @eq:lim-beer cho $\sigma = \alpha_\mathrm{a}/N = \qty{1.9e-29}{m^2}$. Một phân tử nước có kích thước khoảng \qty{0.3}{nm}, nên nó chắn một diện tích khoảng $10^{-19}\ \mathrm{m^2}$. Nó chỉ bắt được một photon ánh sáng đỏ chiếu vào chỉ khoảng hai phần mười tỉ diện tích đó.

::: figure fig:lim-water {fig=e3-13-water width=1}
Sự hấp thụ của nước tinh khiết. (a) Hệ số hấp thụ theo bước sóng, trên thang logarit. Các chấm là số đo của Pope và Fry, từ \qty{380}{nm} đến \qty{700}{nm} [@pope1997]. Đường liền là bảng cũ hơn của Segelstein, lấy từ bộ dữ liệu `refractive-index`, kéo dài xa hơn vào vùng hồng ngoại. Dưới khoảng \qty{500}{nm} nó nằm cao hơn hẳn các chấm, gần gấp chín lần ở \qty{417.5}{nm}. (b) Phần ánh sáng trắng, có công suất bằng nhau ở mỗi bước sóng, còn lại sau 1, 4, 10 và 30 mét nước. Hình dùng các giá trị của Pope và Fry, và của Segelstein trên \qty{700}{nm}. Các ô vuông cho thấy màu của nó, kể cả độ sáng.
:::

Hình cho thấy bảng cũ hơn, của Segelstein [@segelstein1981], khớp với Pope và Fry ở vùng đỏ, nhưng nằm cao hơn họ rất nhiều ở vùng lam. Ở nơi sự hấp thụ yếu như vậy, ánh sáng bị tán xạ ra khỏi chùm khó phân biệt với ánh sáng bị hấp thụ. Hốc tích phân giữ lại ánh sáng tán xạ, nên nó chỉ đo sự hấp thụ.

Vì sao nước lại hấp thụ trong vùng đỏ? Các electron của nó chỉ hấp thụ trong vùng tử ngoại, và các phân tử của nó dao động trong vùng hồng ngoại. Dao động co giãn của liên kết giữa oxy và hydro hấp thụ gần \qty{3}{\mu m}, số hạng cuối trong phép khớp Sellmeier của nước (@tbl:lim-resonances). Braun và Smirnov chỉ ra rằng sự hấp thụ trong vùng đỏ đến từ các họa âm của dao động này [@braun1993]. Một photon ánh sáng đỏ kích thích cùng lúc bốn lượng tử dao động trở lên. Các họa âm này yếu, với các dải ở \qty{760}{nm}, \qty{660}{nm} và \qty{605}{nm}. Hai ông thấy màu xanh lam khi nhìn ánh sáng trắng qua một ống nước dài \qty{3}{m}. Nước nặng, $\mathrm{D_2O}$, có các nguyên tử nặng hơn, nên mọi dao động của nó có tần số thấp hơn. Các họa âm của nó dời ra khỏi vùng nhìn thấy, và nước nặng không màu. Braun và Smirnov gọi nước là "ví dụ duy nhất trong tự nhiên mà màu sắc bắt nguồn từ các chuyển dời dao động".

::: check chk:lim-absorption
1. Một lớp dày \qty{5}{mm} cho đi qua \qty{80}{\%} ánh sáng bên trong nó. Một lớp dày \qty{20}{mm} cho đi qua bao nhiêu phần?
2. Một dung dịch thuốc nhuộm có độ hấp thụ 0,30 trong một cuvet dài \qty{10}{mm}. Ở nồng độ gấp đôi, trong một cuvet dài \qty{5}{mm}, nó có độ hấp thụ bao nhiêu?
3. Dùng các giá trị của Pope và Fry ở \qty{650}{nm} để tìm độ sâu của lớp nước làm ánh sáng màu đó giảm một nửa.
4. Vì sao một chất đục không tuân theo @eq:lim-beer chỉ với hệ số hấp thụ?
:::
