---
title: Kiểm tra cột mốc
source: content/E3-optics/99-back/05-e3-milestone-check.md
source_hash: "728a0abd"
translator: agent
reviewed_by: ""
---

Cột mốc của cuốn sách có hai phần. Ở phần thứ nhất bạn chụp ảnh các ảnh nhiễu xạ của một sợi tóc, một khe và một cách tử trong chùm tia của bút laser (các Chương 10 và 11). Sau đó bạn đặt các biến đổi Fourier của hình dạng của chúng chồng lên các bức ảnh. Ở phần thứ hai bạn làm một máy quang phổ từ một đĩa DVD và một điện thoại, và tách vạch vàng của natri thành hai vạch của nó (Chương 12). Trang này đặt các kết quả cạnh nhau. Sau đó nó đưa ra hai bài toán cho mỗi phần trong năm phần của cuốn sách, và mỗi bài toán nối hai chương trở lên. Trước khi đọc một hàng, hãy tìm kết quả trong lần làm của chính bạn, hoặc làm lại phần phân tích trên giấy. Nếu một hàng làm bạn khó hiểu, hãy đọc lại mục ghi trong ngoặc.

## Sợi tóc và khe

| Vật cản | Hệ số góc của $D_m$ theo $m$ (mm) | Bề rộng từ @eq:dif-lab-width | Mô hình của bản mô phỏng | Đối chiếu |
| --- | --- | --- | --- | --- |
| sợi tóc | $35{,}24 \pm 0{,}09$ | $73{,}8 \pm \qty{0.7}{\micro m}$ | \qty{74}{\micro m} | tóc của người trẻ tuổi, $69 \pm 8$ đến $89 \pm \qty{7}{\micro m}$ [@loussouarn2016] |
| khe làm từ hai lưỡi dao cạo | $26{,}19 \pm 0{,}14$ | \qty{99.3}{\micro m} | \qty{100}{\micro m} | một tờ giấy in |

: Các bề rộng trong bản ghi mô phỏng của @sec:dif-hair-lab, từ các khoảng tối của @tbl:dif-lab-gaps, với tường ở $L = \qty{2.00}{m}$ và ánh sáng \qty{650}{nm}. {#tbl:e3-ms-widths}

Phép khớp cho hệ số góc tới 0,3 phần trăm, và nhãn của bút laser thêm 0,8 phần trăm, nên bề rộng đúng tới khoảng 1 phần trăm. Một panme đọc tới \qty{0.01}{mm} cho 0,07 hoặc \qty{0.08}{mm}, thô hơn, chia vạch gấp khoảng mười lần độ bất định này. Sợi tóc và khe cho cùng một quy luật, vì theo nguyên lí Babinet một dải chắn và một khe cùng bề rộng có cùng ảnh nhiễu xạ bên ngoài phần trung tâm (@sec:dif-babinet).

## Ảnh nhiễu xạ so với biến đổi Fourier

| Đại lượng | Đo được | Từ biến đổi Fourier | Độ lệch |
| --- | --- | --- | --- |
| đỉnh của các dải sáng bên của khe (mm) | 18, 31, 44 | 18,2; 31,3; 44,2 | dưới 1 phần trăm |
| $I/I_0$ của các dải sáng bên | 0,044; 0,018; 0,008 | 0,047; 0,016; 0,008 | trong phạm vi một giá trị điểm ảnh |
| bề rộng của khe, từ các khoảng tối | \qty{102}{\micro m} | | |
| chu kì của cách tử, bậc 1, 2, 3 | 10,02; 9,97; \qty{10.02}{\micro m} | \qty{10.00}{\micro m}, 100 vạch trên milimét | 0,3 phần trăm |
| chu kì của lưới, từ các chấm sáng ở $f = \qty{0.50}{m}$ | \qty{0.246}{mm} | \qty{0.25}{mm} khi đếm được 40 lỗ trong \qty{10}{mm} | 2 phần trăm |

: Bản ghi mô phỏng của @sec:fop-milestone-lab so với các biến đổi Fourier của các vật cản, với khe và cách tử cách tường \qty{2.00}{m} và \qty{1.00}{m}. {#tbl:e3-ms-transforms}

Các dải sáng của khe chỉ khớp với $\lvert T\rvert^2$ sau khi các giá trị điểm ảnh được đổi ngược về độ rọi năng lượng với số mũ 2,2. Các giá trị thô sẽ đặt vào dải sáng thứ nhất một phần tư ánh sáng của phần trung tâm, nhiều gấp năm lần. Khe là một khe mới, chỉnh bằng một dải giấy, nên bề rộng của nó hơi khác khe của Chương 10. Lưới cho thấy mặt kia của biến đổi Fourier: thấu kính của kính lão đưa ảnh nhiễu xạ ở xa về mặt phẳng tiêu của nó, cách \qty{0.50}{m} (@sec:fop-lens).

## Vạch kép của natri

| Nguồn sáng | D2 (nm) | D1 (nm) | Khoảng cách (nm) | Cách nhau (điểm ảnh) |
| --- | --- | --- | --- | --- |
| nắng trên giấy, vạch tối | $589{,}03 \pm 0{,}05$ | $589{,}64 \pm 0{,}05$ | $0{,}61 \pm 0{,}06$ | 4,2 |
| đèn natri áp suất thấp, vạch sáng | $589{,}01 \pm 0{,}05$ | $589{,}61 \pm 0{,}05$ | $0{,}60 \pm 0{,}06$ | 4,1 |
| NIST, trong không khí [@kramida2026] | 588,995 | 589,592 | 0,597 | |

: Các vạch D trong bản ghi mô phỏng của @sec:grt-dvd-lab. Phép hiệu chuẩn bằng năm vạch thủy ngân cho bước rãnh $d = \qty{736.2}{nm}$ và $\theta_\mathrm{c} = 49{,}84^\circ$, với $k = \qty{0.146}{nm}$ cho mỗi điểm ảnh gần \qty{589}{nm}. {#tbl:e3-ms-doublet}

Cả bốn vạch khớp với NIST trong phạm vi độ bất định của chúng, và cả hai khoảng cách khớp với \qty{0.597}{nm} trong phạm vi một độ lệch chuẩn. Vậy hai vạch đã được tách, và khoảng cách giữa chúng được đo tới 10 phần trăm. Phép khớp cho bước rãnh thấp hơn 0,7 phần trăm so với \qty{741}{nm} của đĩa DVD mô hình, nằm gọn trong tiêu chuẩn. Ngoài các vạch thủy ngân, phép hiệu chuẩn là ngoại suy, và H$\alpha$ đọc cao hơn \qty{0.14}{nm}.

## Điểm chung của hai phần

Cả hai phần đều đọc một độ dài từ một ảnh của ánh sáng, và cả hai dùng cùng một phương trình theo hai chiều. Ở phần thứ nhất bước sóng đã biết, và ảnh nhiễu xạ cho bề rộng của một sợi tóc hay chu kì của một cách tử. Ở phần thứ hai, chu kì của đĩa DVD được tìm trước từ các vạch đã biết, rồi ảnh cho các bước sóng chưa biết. Trong cả hai, thang của ảnh là $\lambda/d$, và độ sắc nét của một chi tiết do số chu kì hoặc bề rộng của khẩu độ mà ánh sáng phủ quyết định. Phần thứ hai chỉ cần khoảng một nghìn rãnh của đĩa DVD, vì hai vạch D chênh nhau khoảng một phần nghìn bước sóng của chúng (các bài 5 và 8 dưới đây).

## Phần I: tia sáng và ảnh

Hãy giải mỗi bài trên giấy trước khi đọc đáp số. Đáp số của mỗi phần nằm sau hai bài của phần đó.

1. Bài này chỉ làm trên giấy. Vật kính của kính thiên văn ở @lab:opi-two-lens-telescope, với $f_\mathrm{o} = \qty{101.8}{mm}$ và độ mở $D = \qty{40.0}{mm}$, tạo ảnh của Mặt Trời trên một tấm bìa. Tìm đường kính của ảnh (@eq:lit-sun-angle). Tìm số lần độ rọi năng lượng trên tấm bìa lớn hơn độ rọi của ánh nắng, nếu mỗi mặt trong hai mặt của thấu kính phản xạ 4 phần trăm (@eq:frs-normal-rt), và tìm độ rọi đó với ánh nắng \qty{1.0}{kW/m^2}. Tìm bán kính của đĩa Airy ở \qty{550}{nm} (@eq:opi-airy-radius), và cho biết nhiễu xạ hay kích thước của Mặt Trời quyết định kích thước của ảnh. (Các Chương 1, 3, 4 và 10)
2. Cũng kính thiên văn đó có thị kính $f_\mathrm{e} = \qty{25.9}{mm}$. Tìm góc nhỏ nhất mà vật kính phân giải được ở \qty{550}{nm} (@eq:dif-rayleigh). Tìm góc nhỏ nhất mà mắt phân giải được qua kính thiên văn, nếu mắt thường phân giải được $1'$ (@sec:opi-resolution). Giới hạn nào quyết định, và chi tiết nhỏ nhất mà kính cho thấy trên một bức tường cách \qty{25}{m} là bao nhiêu? Tìm tiêu cự của thị kính làm hai giới hạn bằng nhau. (Các Chương 4 và 10)

### Đáp số

1. Ảnh có đường kính $f_\mathrm{o}\alpha_\odot = \qty{101.8}{mm} \times 9{,}30 \times 10^{-3} = \qty{0.947}{mm}$. Thấu kính thu ánh sáng của một diện tích lớn gấp $(D/d)^2 = (40{,}0/0{,}947)^2 = 1785$ lần diện tích của ảnh, và cho qua $0{,}96^2 = 0{,}92$ phần của nó. Vậy tấm bìa nhận độ rọi năng lượng khoảng 1650 lần ánh nắng, khoảng \qty{1.6}{MW/m^2}. Đó là lí do một thấu kính để dưới nắng có thể gây cháy. Thấu kính có $N = 101{,}8/40{,}0 = 2{,}55$, nên $r_\mathrm{A} = 1{,}22 \times \qty{550}{nm} \times 2{,}55 = \qty{1.7}{\micro m}$. Ảnh có bán kính \qty{473}{\micro m}, gấp 280 lần đĩa Airy, nên kích thước của Mặt Trời quyết định nó. Ảnh là một bức hình của đĩa Mặt Trời.
2. Vật kính phân giải $\theta_\mathrm{R} = 1{,}22 \times \qty{550}{nm}/\qty{40.0}{mm} = 1{,}68 \times 10^{-5}$ rad. Số bội giác là $f_\mathrm{o}/f_\mathrm{e} = 3{,}93$. Mắt phân giải $1' = 2{,}91 \times 10^{-4}$ rad, và qua kính thiên văn là $2{,}91 \times 10^{-4}/3{,}93 = 7{,}40 \times 10^{-5}$ rad, lớn gấp 4,4 lần của vật kính. Vậy mắt là giới hạn. Trên bức tường, kính cho thấy các chi tiết $\qty{25}{m} \times 7{,}40 \times 10^{-5} = \qty{1.85}{mm}$, trong khi giới hạn của vật kính là \qty{0.42}{mm}. Hai giới hạn bằng nhau ở số bội giác $2{,}91 \times 10^{-4}/1{,}68 \times 10^{-5} = 17{,}3$, với $f_\mathrm{e} = \qty{101.8}{mm}/17{,}3 = \qty{5.9}{mm}$. Một thị kính mạnh hơn làm ảnh lớn hơn nhưng không cho thấy chi tiết mới.

## Phần II: ánh sáng là sóng vectơ

3. Ánh nắng chiếu xuống một mặt hồ phẳng lặng, $n = 1{,}333$, dưới góc Brewster. Tìm góc tới (@eq:frs-brewster), góc khúc xạ, và phần ánh nắng mà mặt hồ phản xạ (@eq:frs-sine-forms). Trường của ánh sáng phản xạ hướng theo phương nào? Một cặp kính râm phân cực, coi như các tấm lí tưởng, có trục nghiêng $10^\circ$ so với phương thẳng đứng. Tìm phần ánh nắng đến mắt sau mặt hồ và kính (@eq:pol-malus-real). (Các Chương 5 và 6)
4. Một lăng kính vuông góc bằng N-BK7, $n = 1{,}5168$, gửi ánh sáng trở lại theo đường cũ. Ánh sáng đi vào mặt dài của nó theo phương vuông góc, và phản xạ ở hai mặt ngắn, mỗi lần dưới góc $45^\circ$. Chứng tỏ rằng cả hai lần phản xạ đều là phản xạ toàn phần. Tìm hiệu pha $\Delta$ giữa p và s ở một lần phản xạ (@eq:frs-tir-delta) và sau cả hai lần. Ánh sáng phân cực thẳng đi vào ở góc $45^\circ$ so với mặt phẳng tới. Mô tả ánh sáng đi ra (@sec:pol-states), cùng phương của trục dài theo các trục cố định. Những trạng thái phân cực thẳng nào đi ra không đổi? (Các Chương 5 và 6)

### Đáp số

3. $\tan\theta_\mathrm{B} = 1{,}333$, nên $\theta_\mathrm{B} = 53{,}1^\circ$. Ở góc Brewster tia phản xạ và tia khúc xạ vuông góc với nhau, nên $\theta_2 = 36{,}9^\circ$. Khi đó $R_\mathrm{s} = \sin^2(\theta_1 - \theta_2)/\sin^2(\theta_1 + \theta_2) = \sin^2 16{,}2^\circ = 0{,}078$, và $R_\mathrm{p} = 0$. Một nửa ánh nắng không phân cực là s, nên mặt hồ phản xạ 0,039 của nó, toàn bộ có trường vuông góc với mặt phẳng tới, tức là nằm ngang. Trục của kính hợp với trường đó góc $80^\circ$ và cho qua $\cos^2 80^\circ = 0{,}030$ của nó. Vậy $0{,}030 \times 0{,}039 = 0{,}0012$ của ánh nắng đến mắt, 3 phần trăm của ánh chói. Với trục thẳng đứng, không có gì qua được.
4. Góc giới hạn là $\arcsin(1/1{,}5168) = 41{,}2^\circ$, nhỏ hơn $45^\circ$, nên cả hai lần phản xạ đều là phản xạ toàn phần. Với $n = 1/1{,}5168$, $\tan(\Delta/2) = \cos 45^\circ\sqrt{0{,}5 - 0{,}4347}/0{,}5 = 0{,}362$, nên $\Delta = 39{,}8^\circ$ ở mỗi lần phản xạ. Hai lần phản xạ có chung một mặt phẳng tới, nên các pha cộng lại thành $79{,}5^\circ$. Các mặt mà ánh sáng đi qua theo phương vuông góc không đổi pha. Elip hướng theo phương nào? Lấy các trục cố định, $x$ nằm trong mặt phẳng tới và $y$ vuông góc với nó. Với các mũi tên quy chiếu của @sec:frs-coefficients, $r_\mathrm{s} = \mathrm{e}^{\mathrm{i}\delta_\mathrm{s}}$ và $r_\mathrm{p} = -\mathrm{e}^{\mathrm{i}\delta_\mathrm{p}}$ (@sec:frs-tir). Theo dõi các mũi tên qua cả hai mặt: thành phần $y$ quay lại nhân với $\mathrm{e}^{2\mathrm{i}\delta_\mathrm{s}}$, còn thành phần $x$ nhân với $-\mathrm{e}^{2\mathrm{i}\delta_\mathrm{p}}$. Nếu không có các độ lệch pha, một đường thẳng hợp $45^\circ$ với mặt phẳng tới sẽ quay lại thành đường thẳng hợp $45^\circ$ ở phía bên kia, vuông góc với đường thẳng lúc đi vào. Độ lệch pha $79{,}5^\circ$ mở đường thẳng đó thành một elip. Trục dài của elip nằm theo đường thẳng đối xứng đó, và tỉ số hai trục là $\tan 39{,}8^\circ = 0{,}83$. Ánh sáng phân cực thẳng nằm trong mặt phẳng tới hoặc vuông góc với nó chỉ có một thành phần và đi ra vẫn phân cực thẳng.

## Phần III: giao thoa

5. Một đèn natri áp suất thấp chiếu sáng giao thoa kế Michelson của @lab:ifr-michelson-kitchen. Hai vạch của nó ở 588,995 và \qty{589.592}{nm} trong không khí (@tbl:e3-lines), và các đường đi nằm trong không khí. Tìm hiệu $\Delta\sigma$ của các số sóng của chúng. Với @eq:coh-doublet, tìm gương phải dịch bao xa từ vị trí hai đường đi bằng nhau đến lúc các vân mất lần đầu, và từ một lần vân trở lại đến lần sau. Có bao nhiêu vân đi qua trong lần dịch đó? So sánh con số này với $\lambda/\delta\lambda$ của vạch kép. (Các Chương 7, 8 và 12)
6. Một etalon gồm hai gương với $R = 0{,}90$ và khe không khí \qty{0.10}{mm} nhìn vào cùng ngọn đèn đó. Tìm độ mịn của nó (@eq:fpi-finesse), bậc $m$ của nó ở \qty{589.3}{nm} theo pháp tuyến, năng suất phân giải của nó (@eq:fpi-resolving) và $\delta\lambda$ nhỏ nhất mà nó phân giải được. Tìm khoảng phổ tự do của nó theo héc và theo nanômét (@eq:fpi-fsr). Nó có tách được hai vạch D mà không làm lẫn các bậc không? (Các Chương 9 và 12)

### Đáp số

5. $\Delta\sigma = 1/\qty{588.995}{nm} - 1/\qty{589.592}{nm} = \qty{1719}{m^{-1}}$. Thừa số $\cos(\pi\Delta\sigma\,x)$ bằng không lần đầu ở hiệu đường đi $x = 1/(2\Delta\sigma) = \qty{0.291}{mm}$, mà gương tạo ra khi dịch \qty{0.145}{mm}. Độ rõ của vân trở lại mỗi khi $x$ tăng thêm $1/\Delta\sigma = \qty{0.582}{mm}$, tức gương dịch \qty{0.291}{mm}. Trong lần dịch đó có $0{,}582\ \mathrm{mm}/\qty{589.29}{nm} = 987$ vân đi qua. Đó chính là $\bar\lambda/\delta\lambda = 589{,}29/0{,}597 = 987$: cứ sau 987 vân thì một vạch vượt vạch kia đúng một vân.
6. $\mathcal{F} = \pi\sqrt{0{,}90}/(1 - 0{,}90) = 29{,}8$. Theo pháp tuyến $m = 2d/\lambda = \qty{0.20}{mm}/\qty{589.3}{nm} = 339$. Năng suất phân giải là $m\mathcal{F} = 1{,}01 \times 10^4$, nên $\delta\lambda = \qty{0.058}{nm}$, và hai vạch D cách nhau mười lần độ rộng này. Khoảng phổ tự do là $c/2d = \qty{1.50e12}{Hz}$, tức $\lambda^2/2d = \qty{1.74}{nm}$. Con số này gấp ba khoảng cách của hai vạch D, nên hai vạch của một bậc không lấn sang bậc kế tiếp. Etalon phân giải gấp mười lần mức vạch kép cần, với khe chỉ \qty{0.1}{mm}.

## Phần IV: nhiễu xạ và quang phổ

7. Một cách tử có chu kì $d = \qty{10.0}{\micro m}$ và các khe rộng $a = \qty{5.0}{\micro m}$. Ánh sáng \qty{650}{nm} chiếu vuông góc vào nó. Tìm phần ánh sáng của phần trung tâm trong các bậc 1, 2 và 3 (@eq:grt-order-share). Cách tử đặt trước kính lão $+2{,}0$ điôp. Tìm vị trí các chấm sáng trong mặt phẳng tiêu của kính (@eq:fop-scale), với tần số không gian $m/d$ của bậc $m$. (Các Chương 10, 11 và 12)
8. Đĩa DVD trong bản ghi mẫu của @sec:grt-dvd-lab có $d = \qty{736.2}{nm}$. Ánh sáng phải phủ bao nhiêu rãnh ở bậc một để phân giải hai vạch D (@eq:grt-resolving), và dải đó rộng bao nhiêu? Với $k = \qty{0.146}{nm}$ cho mỗi điểm ảnh, hai vạch cách nhau bao nhiêu điểm ảnh? Tìm hiệu đường đi giữa các tia từ hai mép của dải đó, và so sánh với bài 5. (Các Chương 7, 8 và 12)

### Đáp số

7. Với $a/d = 1/2$ phần ánh sáng là $\left[\sin(\pi m/2)/(\pi m/2)\right]^2$. Kết quả là $4/\pi^2 = 0{,}405$ với $m = 1$, bằng không với $m = 2$, và $4/(9\pi^2) = 0{,}045$ với $m = 3$. Kính có $f = \qty{0.50}{m}$, nên chấm bậc $m$ nằm ở $X = \lambda f m/d$, tức $m$ lần \qty{32.5}{mm}, tính từ tâm: \qty{32.5}{mm} và \qty{97.5}{mm}, còn chỗ \qty{65}{mm} thì tối. Một bậc hai yếu trong ảnh chụp cho biết các khe không đúng bằng một nửa chu kì.
8. $N = \lambda/\delta\lambda = 589{,}29/0{,}597 = 987$ rãnh, một dải rộng $987 \times \qty{736.2}{nm} = \qty{0.73}{mm}$. Hai vạch cách nhau $0{,}597/0{,}146 = 4{,}1$ điểm ảnh, như trong bản ghi. Ở bậc $m$, các tia từ hai mép chênh nhau một đường đi $Nm\lambda = 987 \times \qty{589.3}{nm} = \qty{0.58}{mm}$. Đó là độ dịch đường đi của bài 5, sau đó hai vạch lệch nhau đúng một vân. Một cách tử và một giao thoa kế Michelson chỉ phân giải được hai vạch nếu chúng tạo ra các đường đi chênh nhau $\lambda^2/\delta\lambda$.

## Phần V: ánh sáng trong vật chất

9. Một lăng kính N-BK7 với $A = 60^\circ$ đặt ở góc lệch cực tiểu cho \qty{589.29}{nm}, nơi công thức của SCHOTT cho $n = 1{,}51673$ và $\mathrm{d}n/\mathrm{d}\lambda = -4{,}15 \times 10^{-5}$ trên nanômét. Tìm góc tới (@eq:rfr-min-deviation), $\mathrm{d}\delta_\mathrm{m}/\mathrm{d}n$ (@eq:lim-prism-dn), và góc giữa hai vạch D. Một lăng kính phân giải $\lambda/\delta\lambda = b\,\lvert\mathrm{d}n/\mathrm{d}\lambda\rvert$, trong đó $b$ là chiều dài của đáy mà ánh sáng phủ. Một lăng kính có $b = \qty{50}{mm}$ có tách được hai vạch D không? So sánh độ trải góc của nó với độ trải góc của đĩa DVD ở bài 8 ở bậc một, với ánh sáng chiếu vuông góc vào đĩa. (Các Chương 2, 12 và 13)
10. Độ dày quang học của không khí theo phương thẳng đứng là $\tau = 0{,}092$ ở \qty{550}{nm} (@sec:lim-scattering). Chuyển nó sang \qty{450}{nm} và \qty{700}{nm} bằng @eq:lim-rayleigh-air, với các chiết suất của @ex:lim-blue-red. Tìm phần ánh nắng trực tiếp đến mặt đất ở mỗi bước sóng, khi Mặt Trời ở đỉnh đầu. Ở $90^\circ$ so với Mặt Trời bầu trời có $P = 0{,}66$ ở \qty{450}{nm} (@sec:pol-nature). So sánh phần ánh sáng không phân cực trong đó với $\tau$ ở \qty{450}{nm}, và cho biết phép so sánh gợi ý điều gì. (Các Chương 5 và 13)

### Đáp số

9. $\sin\theta_1 = n\sin 30^\circ = 0{,}758$, nên $\theta_1 = 49{,}3^\circ$, và $\mathrm{d}\delta_\mathrm{m}/\mathrm{d}n = 2\sin 30^\circ/\cos 49{,}3^\circ = 1{,}53$. Vậy $\mathrm{d}\delta_\mathrm{m}/\mathrm{d}\lambda = 1{,}53 \times 4{,}15 \times 10^{-5} = 6{,}4 \times 10^{-5}$ rad trên nanômét, và hai vạch D cách nhau $3{,}8 \times 10^{-5}$ rad, tức $7{,}8''$. Lăng kính phân giải $\qty{50}{mm} \times 4{,}15 \times 10^{-5}\ \mathrm{nm^{-1}} = 2070$, lớn hơn 987 mà vạch kép cần, nên nó tách được hai vạch, nhưng chỉ với một buồng ảnh dài. Với đĩa DVD, bậc một đi ra ở $\sin\theta = 589{,}29/736{,}2$, $\theta = 53{,}2^\circ$, với $\mathrm{d}\theta/\mathrm{d}\lambda = 1/(d\cos\theta) = 2{,}27 \times 10^{-3}$ rad trên nanômét. Con số này gấp 36 lần độ trải của lăng kính, và hai vạch D cách nhau $4{,}7'$.
10. $\tau$ tỉ lệ với $(n - 1)^2/\lambda^4$. Ở \qty{450}{nm}, $\tau = 0{,}092 \times (2{,}805/2{,}778)^2 \times (550/450)^4 = 0{,}21$. Ở \qty{700}{nm}, $\tau = 0{,}092 \times (2{,}758/2{,}778)^2 \times (550/700)^4 = 0{,}035$. Các phần $\mathrm{e}^{-\tau}$ là 0,81 và 0,97. Không khí lấy đi 19 phần trăm ánh sáng lam của chùm tia trực tiếp và 3 phần trăm ánh sáng đỏ, nên Mặt Trời trông hơi vàng ngay cả khi ở đỉnh đầu. Với $P = 0{,}66$, bầu trời chứa 0,34 ánh sáng không phân cực. Con số này cùng bậc với $\tau = 0{,}21$, xác suất để ánh sáng đã tán xạ một lần bị tán xạ lại trên đường xuống. Vậy một phần lớn ánh sáng không phân cực của bầu trời đến từ ánh sáng tán xạ hai lần trở lên, phần còn lại do mặt đất và bụi thêm vào.
