---
title: Hằng số Rydberg
source: content/Q1-modern-physics/08-bohr-model/03-bhr-rydberg-constant.md
source_hash: "73a2d79d"
translator: agent
reviewed_by: ""
---

Rydberg và Ritz lấy hằng số của họ từ các vạch. Mẫu của Bohr khẳng định mạnh hơn thế. Hằng số suy ra được từ khối lượng và điện tích của electron, hằng số Planck và tốc độ ánh sáng. Liệu đó có cùng một con số? Câu trả lời đã thử thách mẫu này vào năm 1913. Ngày nay hằng số được biết tới mười hai chữ số. Một dịch chuyển nhỏ của nó năm 2018 kể một câu chuyện về kích thước của proton.

## Hằng số tính từ các hằng số

Mẫu của Bohr cho hằng số của các vạch một công thức. Hằng số đứng trước dấu ngoặc trong @eq:bhr-lines là **hằng số Rydberg**
$$
R_\infty = \frac{m_\mathrm{e}e^4}{8\varepsilon_0^2h^3c}.
$$ {#eq:bhr-rinf}
Kí hiệu $\infty$ nhắc rằng mẫu giữ hạt nhân đứng yên, như thể khối lượng của nó là vô hạn. Với hằng số này, các mức ở @eq:bhr-energy là $E_n = -hcR_\infty/n^2$. Các tích $R_\infty c$ và $hcR_\infty$ là tần số Rydberg và năng lượng Rydberg.

::: example ex:bhr-rinf-value (Hằng số Rydberg tính từ các hằng số)
Tính $R_\infty$, $R_\infty c$ và $hcR_\infty$ từ $m_\mathrm{e} = \const{m_e}$, $\varepsilon_0 = \const{epsilon_0}$ và các giá trị chính xác của $e$, $h$ và $c$.

Thế các giá trị vào @eq:bhr-rinf, tất cả theo đơn vị SI. Thương số là $R_\infty = \const[8]{R_inf}$. Tần số Rydberg là $R_\infty c = \qty{3.2898420e15}{Hz}$, và năng lượng Rydberg là $hcR_\infty = \qty{2.1798724e-18}{J} = \qty{13.605693}{eV}$. Bảng các hằng số cho $R_\infty = \const{R_inf}$.
:::

Hằng số tính từ các hằng số lớn hơn $R_\mathrm{H} = \qty{1.096791e7}{m^{-1}}$ của vạch H-alpha 5,30 phần $10^4$. Đó chính là sai số ở @ex:bhr-halpha-energy. Nó gần bằng $m_\mathrm{e}/m_\mathrm{p} = 5{,}446 \times 10^{-4}$, tỉ số giữa khối lượng electron và khối lượng proton. Mục 4 cho thấy chuyển động của proton gây ra sai số này. Phần còn lại, 1,4 phần $10^5$, chủ yếu đến từ cấu trúc tinh tế của các vạch, ở Mục 5.

Ngày nay sự trùng khớp này không còn là một phép thử của mẫu, vì các hằng số tương quan với nhau. CODATA không đo $m_\mathrm{e}$ và $\varepsilon_0$ một cách riêng rẽ. Họ tìm $R_\infty$ từ hiđrô, và hằng số cấu trúc tinh tế $\alpha$ từ các thí nghiệm khác. Rồi họ tính khối lượng electron từ hai hằng số ấy, $m_\mathrm{e} = 2hR_\infty/(\alpha^2c)$, và hằng số điện $\varepsilon_0 = e^2/(2\alpha hc)$. Thế chúng vào @eq:bhr-rinf thì $\alpha$ triệt tiêu: công thức trả lại đúng $R_\infty$ đã đưa vào. Vì vậy không thể kết hợp các độ bất định của $m_\mathrm{e}$ và $\varepsilon_0$ như thể chúng độc lập.

Phép thử năm 1913 dùng các hằng số độc lập. Bohr lấy $e = 4{,}7 \times 10^{-10}$ đơn vị tĩnh điện, $e/m_\mathrm{e} = 5{,}31 \times 10^{17}$ đơn vị ấy trên mỗi gam, và $h = 6{,}5 \times 10^{-27}$ erg giây. Ông tìm được $R_\infty c = \qty{3.1e15}{Hz}$, so với $\qty{3.290e15}{Hz}$ từ các vạch [@bohr1913]. Hai giá trị lệch nhau 6 phần trăm, nằm trong mức mà các hằng số còn bất định của năm 1913 cho phép. Với cùng các giá trị ấy, ông thu được đường kính $2a_0 = \qty{1.1e-8}{cm}$ và năng lượng ion hoá $\qty{13}{eV}$.

## Một hằng số biết tới mười hai chữ số

Độ bất định chuẩn tương đối của $R_\infty$ là $1{,}1 \times 10^{-12}$ [@mohr2025]. Ít hằng số đo được nào được biết tốt như vậy. Lí do là tần số là đại lượng mà vật lí đo tốt nhất. Đồng hồ xêsi hiện thực hoá giây tới vài phần $10^{16}$. Các vạch của hiđrô là những tần số, và hằng số Rydberg đặt thang cho chúng.

Vạch được đo tốt nhất là bước nhảy giữa trạng thái cơ bản và trạng thái $n = 2$. Một laser ở $\qty{243}{nm}$ nâng nguyên tử lên bằng hai photon cùng lúc, nên tần số của bước nhảy gấp đôi tần số của laser. Năm 2011, Parthey và các cộng sự đo tần số này so với một đồng hồ xêsi [@parthey2011]:
$$
\nu_\mathrm{1S\text{-}2S} = \qty{2466061413187035(10)}{Hz},
$$ {#eq:bhr-1s2s}
với độ bất định tương đối $4{,}2 \times 10^{-15}$. Mẫu Bohr với hiệu chỉnh của Mục 4 cho $\frac{3}{4}R_\mathrm{H}c = \qty{2.466038e15}{Hz}$, thấp hơn 9 phần triệu. Chênh lệch này đến từ thuyết tương đối và điện động lực học lượng tử. Lí thuyết của chúng đủ tốt để suy ra $R_\infty$ từ tần số đo được tới cỡ một phần $10^{12}$.

## Kích thước của proton

Ở một trạng thái không có mômen động lượng, electron có một phần nhỏ thời gian nằm bên trong proton. Ở đó lực yếu hơn lực Coulomb của một điện tích điểm, nên mức năng lượng dịch lên một chút. Độ dịch tăng theo bình phương bán kính $r_\mathrm{p}$ của điện tích proton. Vì thế một vạch không thể xác định cả $R_\infty$ lẫn $r_\mathrm{p}$, nhưng hai vạch thì có thể.

Năm 2010, Pohl và các cộng sự tạo ra hiđrô có một muon thế chỗ electron [@pohl2010]. Muon nặng gấp 207 lần electron, và quỹ đạo của nó nhỏ hơn 186 lần. Các mức của nó cảm nhận kích thước của proton mạnh hơn hàng triệu lần. Họ tìm được $r_\mathrm{p} = \qty{0.84184(67)}{fm}$. CODATA 2006 cho $\qty{0.8768(69)}{fm}$ từ hiđrô thường và từ sự tán xạ electron, @fig:bhr-rydberg-history. Hai giá trị lệch nhau 5,0 lần độ bất định của hiệu giữa chúng.

::: figure fig:bhr-rydberg-history {fig=q1-08-rydberg-history width=1}
Các giá trị CODATA của hằng số Rydberg và của bán kính proton từ 1998 đến 2022 (bộ dữ liệu `codata-rydberg`), cùng độ bất định chuẩn của chúng. (a) $R_\infty$ trừ đi giá trị năm 2022, chia cho $R_\infty$. (b) Bán kính proton từ năm 2002, cùng giá trị từ hiđrô muon năm 2010 (hình vuông rỗng) [@pohl2010].
:::

CODATA 2018 đưa các phép đo với muon vào, và bán kính giảm xuống $\qty{0.8414(19)}{fm}$ [@tiesinga2021]. Hằng số Rydberg giảm theo, từ $\qty{10973731.568508(65)}{m^{-1}}$ năm 2014 xuống $\qty{10973731.568160(21)}{m^{-1}}$. Độ dịch là 3,2 phần $10^{11}$, gấp 5,4 lần độ bất định mà CODATA 2014 đã đưa ra, @fig:bhr-rydberg-history. Hai lần điều chỉnh dùng chung phần lớn dữ liệu, nên tỉ số này không phải là phép thử về sự ngẫu nhiên. Nó cho thấy một độ bất định được công bố chỉ bao gồm những hiệu ứng đã biết.

::: example ex:bhr-rinf-shift (Độ dịch năm 2018 có ý nghĩa gì với một vạch)
Độ dịch của $R_\infty$ từ 2014 đến 2018 làm tần số 1S-2S tính được dời đi bao nhiêu?

Độ dịch tương đối là $\qty{0.000348}{m^{-1}}/R_\infty = 3{,}17 \times 10^{-11}$. Tần số ở @eq:bhr-1s2s tỉ lệ với $R_\infty$, nên nó dời đi $3{,}17 \times 10^{-11} \times \qty{2.466e15}{Hz} = \qty{78}{kHz}$. Phép đo chỉ bất định $\qty{10}{Hz}$. Vậy tần số đo được vẫn ở nguyên chỗ cũ. Cái thay đổi là phần của nó đến từ kích thước của proton.
:::

::: check chk:bhr-rydberg-constant
1. Chứng tỏ rằng đơn vị của $m_\mathrm{e}e^4/(\varepsilon_0^2h^3c)$ là $\mathrm{m^{-1}}$.
2. Năng lượng Rydberg là $\qty{13.606}{eV}$. Bước sóng của photon có năng lượng này là bao nhiêu, và nó gần vạch nào của hiđrô?
3. Vì sao giá trị đo được của một vạch hiđrô không thể tự nó cho hằng số Rydberg tới mười hai chữ số?
:::
