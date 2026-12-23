---
title: "Lượng tử trong chất rắn: nhiệt dung của Einstein"
source: content/Q1-modern-physics/03-heat-radiation/07-bbr-solids.md
source_hash: "bcce127f"
translator: agent
reviewed_by: ""
---

Chương 1 để lại vấn đề thứ hai. Định luật Dulong và Petit đúng cho các kim loại nặng ở nhiệt độ phòng. Nhưng nó sai cho các chất rắn nhẹ và cứng, và với graphit nó sai một thừa số ba (@sec:cri-equipartition). Năm 1907 Albert Einstein áp dụng dao động tử có bậc của Planck cho dao động của các nguyên tử trong tinh thể [@einstein1907]. Mục này suy ra nhiệt dung của ông và làm khớp nó với các phép đo kim cương mà ông đã dùng. Sau đó mục này so sánh kim cương với đồng và chì, và chỉ ra chỗ mô hình sai.

## Kim cương của Weber

Từ năm 1872 đến năm 1875 Heinrich Friedrich Weber đo nhiệt dung riêng của kim cương, graphit, bo và silic từ khoảng $\qty{220}{K}$ đến gần $\qty{1260}{K}$ [@weber1875]. Với cả bốn chất, nhiệt dung riêng tăng mạnh theo nhiệt độ. Nhiệt dung của một mol kim cương, $\qty{12}{g}$, tăng theo thừa số 7,2 từ $\qty{222.4}{K}$ đến $\qty{1258}{K}$. Chỉ ở các nhiệt độ cao nhất nó mới đến gần $3R$. Einstein lấy mười hai giá trị của Weber cho kim cương từ các bảng của Landolt và Börnstein và in chúng trong bài báo của ông, theo calo. Bộ dữ liệu `weber1875-diamond` cho bảng của ông, với nhiệt dung đổi sang jun theo $1$ cal $= \qty{4.184}{J}$.

## Một chất rắn gồm các dao động tử

Các nguyên tử của tinh thể dao động quanh những vị trí cố định, nên Einstein coi chúng là các dao động tử có bậc của Planck. **Mô hình Einstein của chất rắn** có ba điều kiện. Mỗi nguyên tử dao động quanh vị trí của nó trong tinh thể, theo ba hướng độc lập, như một dao động tử điều hoà. Mọi dao động tử có cùng tần số $\nu_\mathrm{E}$. Mỗi dao động tử có các năng lượng $nh\nu_\mathrm{E}$ của @eq:bbr-levels, với các xác suất Boltzmann ở nhiệt độ $T$. Một mol có $N_\mathrm{A}$ nguyên tử và do đó $3N_\mathrm{A}$ dao động tử, và @thm:bbr-mean-energy cho năng lượng trung bình của mỗi dao động tử. Thuận tiện là đo bậc $h\nu_\mathrm{E}$ như một nhiệt độ, nhiệt độ Einstein
$$
\Theta_\mathrm{E} = \frac{h\nu_\mathrm{E}}{k_\mathrm{B}}.
$$ {#eq:bbr-einstein-temperature}

::: derivation der:bbr-einstein (Nhiệt dung của chất rắn Einstein)
Với $R = N_\mathrm{A}k_\mathrm{B}$, năng lượng dao động của một mol bằng $3N_\mathrm{A}$ lần @eq:bbr-mean-energy:
$$
U = \frac{3N_\mathrm{A}h\nu_\mathrm{E}}{e^{h\nu_\mathrm{E}/(k_\mathrm{B}T)} - 1} = \frac{3R\,\Theta_\mathrm{E}}{e^{\Theta_\mathrm{E}/T} - 1}.
$$
Ở thể tích không đổi $\nu_\mathrm{E}$ không thay đổi, và nhiệt dung là đạo hàm theo $T$. Với $\mathrm{d}(e^{\Theta_\mathrm{E}/T})/\mathrm{d}T = -(\Theta_\mathrm{E}/T^2)\,e^{\Theta_\mathrm{E}/T}$,
$$
C_V = \frac{\mathrm{d}U}{\mathrm{d}T} = 3R\,\Theta_\mathrm{E}\,\frac{(\Theta_\mathrm{E}/T^2)\,e^{\Theta_\mathrm{E}/T}}{(e^{\Theta_\mathrm{E}/T} - 1)^2}.
$$
:::

Với $y = \Theta_\mathrm{E}/T = h\nu_\mathrm{E}/(k_\mathrm{B}T)$, con số của @sec:bbr-planck, kết quả là
$$
C_V = 3R\,\frac{y^2e^{y}}{(e^{y} - 1)^2} = 3R\left(\frac{y/2}{\sinh(y/2)}\right)^2.
$$ {#eq:bbr-einstein}
Dạng thứ hai có được khi bạn nhân tử và mẫu của dạng thứ nhất với $e^{-y}$: $(e^{y} - 1)^2e^{-y} = (e^{y/2} - e^{-y/2})^2 = 4\sinh^2(y/2)$.

::: theorem thm:bbr-einstein (Nhiệt dung của Einstein) {lean="none: a corollary of quantizedOscillator_meanEnergy, the Lean target of Q1 for the mean energy, which is not written yet"}
Cho một mol chất rắn là $3N_\mathrm{A}$ dao động tử điều hoà độc lập có cùng tần số $\nu_\mathrm{E}$, và cho thể tích không đổi. Mỗi dao động tử có các năng lượng $nh\nu_\mathrm{E}$, $n = 0, 1, 2, \ldots$, với các xác suất Boltzmann ở nhiệt độ $T > 0$. Khi đó nhiệt dung mol là @eq:bbr-einstein. Nó nhỏ hơn $3R$ ở mọi nhiệt độ, tiến đến $3R$ khi $T \to \infty$, và tiến đến 0 khi $T \to 0$.
:::

Ba khẳng định suy ra từ dạng thứ hai. Vì $\sinh u > u$ với $u > 0$, biểu thức trong ngoặc nhỏ hơn 1. Ở nhiệt độ cao $y$ nhỏ, $\sinh(y/2) \approx (y/2)(1 + y^2/24)$, và $C_V \approx 3R(1 - y^2/12)$: sự phân bố đều trở lại, và cùng với nó là định luật Dulong và Petit. Tại $T = \Theta_\mathrm{E}$ nhiệt dung đã bằng $0{,}9207 \times 3R$, và nó đạt $0{,}95 \times 3R$ tại $T = 1{,}271\,\Theta_\mathrm{E}$. Ở nhiệt độ thấp $y$ lớn, và $C_V \approx 3R\,y^2e^{-y}$ giảm về không nhanh hơn mọi luỹ thừa của $T$. Tại $T = \Theta_\mathrm{E}/10$ nó bằng $100e^{-10} = 0{,}0045$ của $3R$. Các dao động tử bị đóng băng ở mức thấp nhất của chúng, như các mode tần số cao của một hốc (@fig:bbr-mean-energy). Một liên kết cứng và một nguyên tử nhẹ cho một tần số cao, $\nu = (1/2\pi)\sqrt{k/m}$, và do đó một $\Theta_\mathrm{E}$ cao. Đây là lí do các chất rắn nhẹ và cứng của @fig:cri-solids nằm xa dưới $3R$ ở nhiệt độ phòng.

## Nhiệt độ Einstein của kim cương

::: example ex:bbr-diamond-theta (Nhiệt độ Einstein của kim cương từ một điểm)
Kim cương của Weber có $C = \qty{7.690}{J/(mol.K)}$ tại $\qty{331.3}{K}$. Tìm nhiệt độ Einstein mà với nó @eq:bbr-einstein đi qua điểm này.

Với $3R = \qty{24.943}{J/(mol.K)}$, điểm này có $C/3R = 7{,}690/24{,}943 = 0{,}3083$. Hàm $g(y) = y^2e^{y}/(e^{y} - 1)^2$ giảm khi $y$ tăng, nên có một nghiệm. Hai giá trị thử kẹp nghiệm: $g(3{,}9) = 0{,}3207$ và $g(4{,}0) = 0{,}3041$. Một đường thẳng giữa chúng cho $y = 3{,}9 + 0{,}1 \times (0{,}3207 - 0{,}3083)/(0{,}3207 - 0{,}3041) = 3{,}975$, và một bước của phương pháp Newton từ đó cho $y = 3{,}9743$ (math3:N1, Chương 7). Khi đó $\Theta_\mathrm{E} = 3{,}9743 \times \qty{331.3}{K} = \qty{1316.7}{K}$.

Einstein đã làm như vậy với điểm này. Bảng của ông cho $T/\Theta_\mathrm{E} = 0{,}2500$ tại $\qty{331.3}{K}$, nên ông lấy $\Theta_\mathrm{E} = \qty{1325}{K}$, với $3R = 5,94$ calo trên mol và kelvin. Tần số là $\nu_\mathrm{E} = k_\mathrm{B}\Theta_\mathrm{E}/h$, và bước sóng của nó trong chân không là $c/\nu_\mathrm{E} = c_2/\Theta_\mathrm{E}$, $\qty{10.9}{\micro m}$ với $\qty{1316.7}{K}$. Einstein cho $\qty{11.0}{\micro m}$ và nói rằng tần số hồng ngoại này của kim cương chưa được biết [@einstein1907].
:::

Một điểm xác định $\Theta_\mathrm{E}$, nhưng mười một điểm kia kiểm tra mô hình. Một phép khớp bình phương tối thiểu với cả mười hai điểm, với trọng số bằng nhau, cho $\Theta_\mathrm{E} = \qty{1296}{K}$, $\nu_\mathrm{E} = \qty{2.700e13}{Hz}$, và căn quân phương của phần dư là $\qty{0.50}{J/(mol.K)}$, @fig:bbr-einstein-solid. Đường cong ứng với $\qty{1325}{K}$ gần nó ở mọi chỗ. Mô hình tốt: một con số mô tả một nhiệt dung thay đổi theo thừa số 7.

::: figure fig:bbr-einstein-solid {fig=q1-03-einstein-solid width=1 interactive=einstein-solid}
Nhiệt dung của kim cương do Weber đo, như Einstein đã in [@weber1875; @einstein1907], với @eq:bbr-einstein cho giá trị bình phương tối thiểu $\Theta_\mathrm{E} = \qty{1296}{K}$ (liền) và cho giá trị $\qty{1325}{K}$ của Einstein (đứt). Phải: các phần dư so với đường liền. Chúng không ngẫu nhiên: chúng giảm từ $+0{,}68$ đến $-0{,}51$ giữa $\qty{222.4}{K}$ và $\qty{413}{K}$ rồi tăng trở lại, và điểm tại $\qty{879.7}{K}$ nằm xa các điểm khác. Trong bản động, bạn đặt $\Theta_\mathrm{E}$ từ $\qty{1000}{K}$ đến $\qty{1600}{K}$ rồi theo dõi đường cong, các phần dư và tổng bình phương của chúng.
:::

Các phần dư có quy luật, và quy luật cho biết nhiều hơn độ lớn của chúng. Phép khớp cho độ bất định chuẩn hình thức $\qty{15}{K}$. Nhưng con số đó giả thiết tản mạn ngẫu nhiên quanh một mô hình đúng, và các phần dư cho thấy hình dạng đường cong không đúng trong chi tiết. Điểm tại $\qty{879.7}{K}$ cao hơn đường cong $\qty{1.25}{J/(mol.K)}$, trong khi các điểm lân cận tại $\qty{520}{K}$ và $\qty{1079.7}{K}$ cách nó trong phạm vi $\qty{0.4}{J/(mol.K)}$. Vậy điểm này có lẽ là một phép đo kém. Không có điểm này, phép khớp cho $\Theta_\mathrm{E} = \qty{1302}{K}$. Các điểm ở nhiệt độ thấp nhất nằm trên đường cong, và điểm thấp nhất, tại $\qty{222.4}{K}$, cao hơn nó 27 phần trăm. Ở đó mô hình sai, và phần sau cho biết vì sao.

## Ba chất rắn trên một đường cong

Nếu mô hình đúng, nhiệt dung chia cho $3R$ là một hàm duy nhất của $T/\Theta_\mathrm{E}$ cho mọi chất rắn. Trong @fig:bbr-three-solids ta kiểm tra điều này với các giá trị JANAF của đồng và chì [@chase1998]. Với mỗi kim loại, điểm tại $\qty{100}{K}$ xác định $\Theta_\mathrm{E}$ như trong @ex:bbr-diamond-theta: đồng có $C_p/3R = 0{,}6419$ ở đó và $\Theta_\mathrm{E} = \qty{235.7}{K}$. Chì có $0{,}9793$ và $\Theta_\mathrm{E} = \qty{50.2}{K}$. Với $\Theta_\mathrm{E}$ của nó, mô hình cho đồng $\qty{22.25}{J/(mol.K)}$ tại $\qty{200}{K}$, nơi JANAF cho $\qty{22.631}{J/(mol.K)}$.

::: figure fig:bbr-three-solids {fig=q1-03-three-solids width=1}
Nhiệt dung của kim cương (Weber), đồng và chì (JANAF, $C_p$) chia cho $3R$, theo $T/\Theta_\mathrm{E}$, với $\Theta_\mathrm{E} = \qty{1296}{K}$, $\qty{235.7}{K}$ và $\qty{50.2}{K}$. Đường cong là @eq:bbr-einstein. Các điểm của ba chất rắn khác nhau nằm gần một đường cong; trên $T \approx \Theta_\mathrm{E}$ các kim loại vượt lên trên $3R$, điều mà mô hình không cho phép.
:::

Ba chất rắn đi theo một đường cong, từ $T/\Theta_\mathrm{E} = 0{,}17$ đến 2,5. Đây là thành công chính của mô hình: độ cứng và khối lượng của các nguyên tử chỉ đi vào qua một nhiệt độ. Kim cương ở $T/\Theta_\mathrm{E} = 0{,}23$ ở nhiệt độ phòng, và mô hình cho $C_V = 0{,}25 \times 3R$ ở đó; chì ở 6, và nhiệt dung của nó gần $3R$.

Trên $T \approx \Theta_\mathrm{E}$ các kim loại vượt lên trên $3R$, đến $1{,}11 \times 3R$ đối với chì tại $\qty{400}{K}$. Mô hình không thể làm điều này, vì hai lí do. Thứ nhất, JANAF cho $C_p$. Chất rắn nở ra khi bị nung nóng có $C_p$ lớn hơn $C_V$, vài phần trăm đối với kim loại gần nhiệt độ phòng. Thứ hai, dao động của kim loại mềm ở gần nhiệt độ nóng chảy không hoàn toàn điều hoà. Cả hai hiệu ứng cũng làm $\Theta_\mathrm{E}$ của chì không chắc chắn. Gần đỉnh đường cong, một thay đổi nhỏ của $C$ cho một thay đổi lớn của $T/\Theta_\mathrm{E}$. Một giá trị $C_p$ tại $\qty{100}{K}$ thấp hơn 1 phần trăm cho $\Theta_\mathrm{E} = \qty{61.1}{K}$ thay vì $\qty{50.2}{K}$. Với đồng, cùng thay đổi đó cho $\qty{238.5}{K}$.

## Chỗ mô hình sai

Các điểm nhiệt độ thấp của kim cương nằm trên đường cong. Mô hình giảm theo khoảng $e^{-\Theta_\mathrm{E}/T}$, còn các phép đo ở nhiệt độ thấp hơn, làm sau năm 1910, giảm chậm hơn nhiều, theo $T^3$. Nguyên nhân là điều kiện thứ hai của mô hình. Các nguyên tử của tinh thể liên kết với nhau, nên chúng chuyển động cùng nhau thành sóng, các sóng âm của tinh thể. Các sóng này có dải tần số từ không đến một giá trị cao nhất. Sóng có bước sóng dài có tần số thấp, và chúng vẫn được kích thích khi các dao động tử tần số $\nu_\mathrm{E}$ đã bị đóng băng. Năm 1912 Peter Debye thay tần số duy nhất của Einstein bằng dải này, đếm như các mode của một hốc. Cách này cho định luật $T^3$ [@debye1912]. Tập C1 Vật lí chất rắn trình bày mô hình của Debye.

Cái sai nằm ở chi tiết, còn kết quả chính vẫn đứng vững. Năng lượng dao động của chất rắn đến theo bậc, như năng lượng của các dao động tử của Planck. Một bậc lớn so với $k_\mathrm{B}T$ làm dao động đóng băng. Đây là lần đầu tiên lượng tử được dùng ngoài lí thuyết bức xạ. Nó cũng trả lời vấn đề thứ hai của Chương 1: sự phân bố đều sai đối với các chuyển động cứng vì các bậc $h\nu$ của chúng lớn so với $k_\mathrm{B}T$.

::: check chk:bbr-solids
1. Vì sao nhiệt dung của Einstein tiến đến $3R$ ở nhiệt độ cao, với mọi giá trị của $\Theta_\mathrm{E}$?
2. Kim cương và chì đều gần $3R$ trong một lò ở $\qty{1500}{K}$. Chất nào trong hai chất cách $3R$ xa hơn ở nhiệt độ phòng, và vì sao?
3. Các phần dư của @fig:bbr-einstein-solid có một quy luật. Vì sao điều này làm độ bất định hình thức $\qty{15}{K}$ quá nhỏ?
:::
