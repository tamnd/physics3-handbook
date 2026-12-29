---
title: Biển electron
source: content/Q2-quantum-mechanics/10-identical-particles/08-idp-sea.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Một miếng đồng cũng là một cái hộp. Mỗi nguyên tử góp một electron, và các electron ấy chạy tự do qua cả miếng. Có $8{,}5 \times 10^{28}$ electron như thế trong một mét khối, và không có hai electron nào được ở cùng một trạng thái. Cái hộp đầy lên đến mức nào?

## Mức trên cùng

Trường trung bình của mọi ion và mọi electron khác gần như phẳng ở bên trong kim loại. Vậy hãy lấy một hình lập phương cạnh $L$, trong đó không có gì ngoài $N$ electron. Các mức là những mức của @eq:agm-cube. Với một miếng lớn, chúng nằm sát nhau đến mức bạn có thể đếm chúng như đếm các điểm trong một thể tích.

::: derivation der:idp-sea (Đổ đầy một hình lập phương)
*Các trạng thái.* Mỗi hàm của vị trí có ba số nguyên $n_1$, $n_2$, $n_3$, từ 1 trở lên. Năng lượng của nó là $E = \varepsilon_0(n_1^2 + n_2^2 + n_3^2)$ với $\varepsilon_0 = h^2/8m_\mathrm{e}L^2$. Hãy vẽ mỗi hàm thành một điểm có ba toạ độ ấy. Khi đó cứ mỗi đơn vị thể tích có một điểm.

*Các trạng thái đã lấp.* Mọi điểm có năng lượng dưới $E_\mathrm{F}$ nằm trong một mặt cầu bán kính $R$, với $R^2 = E_\mathrm{F}/\varepsilon_0$. Chỉ các số dương được tính, và đó là một phần tám của khối cầu.

*Số electron.* Mỗi hàm nhận hai electron. Vậy
$$ N = 2 \times \frac18 \times \frac{4\pi}{3}R^3 = \frac{\pi}{3}\left(\frac{E_\mathrm{F}}{\varepsilon_0}\right)^{3/2} . $$

*Năng lượng.* Giải theo $E_\mathrm{F}$ và viết $n_\mathrm{e} = N/L^3$ cho số electron trên một đơn vị thể tích.
:::

Cạnh của hình lập phương biến mất, và kết quả là
$$ E_\mathrm{F} = \frac{\hbar^2}{2m_\mathrm{e}}\left(3\pi^2n_\mathrm{e}\right)^{2/3} . $$ {#eq:idp-sea}
Mặt trên của biển electron được gọi là năng lượng Fermi. Nó không phụ thuộc vào kích thước của miếng kim loại, chỉ phụ thuộc vào việc các electron được xếp dày đến đâu. Nó đúng cho một sợi dây và cho cả một đồng xu.

::: figure fig:idp-sea {fig=q2-10-sea width=1}
(a) Một hộp kim loại, chứa đầy electron cho đến năng lượng $E_\mathrm{F}$. Mỗi vạch đại diện cho rất nhiều mức. (b) Các năng lượng được chia ra sao. Vùng tô xám chứa mọi electron của đồng ở nhiệt độ không. Đường đứt nét ứng với $\qty{1300}{K}$, gần điểm mà đồng nóng chảy. Chỉ có mép mềm đi một chút.
:::

::: example ex:idp-copper-sea (Các electron trong đồng)
Đồng có khối lượng riêng $\qty{8960}{kg/m^3}$, và một nguyên tử có khối lượng $\qty{1.055e-25}{kg}$. Mỗi nguyên tử góp một electron. Hãy tìm $E_\mathrm{F}$, tốc độ ở mức trên cùng, và nhiệt độ mà tại đó một chất khí gồm những hạt thông thường có năng lượng cỡ này.

*Bao nhiêu.* $n_\mathrm{e} = 8960/(1{,}055 \times 10^{-25})\,\mathrm{m^{-3}} = \qty{8.49e28}{m^{-3}}$.

*Mức trên cùng.* $3\pi^2n_\mathrm{e} = \qty{2.51e30}{m^{-3}}$, và luỹ thừa $\frac23$ của nó là $\qty{1.85e20}{m^{-2}}$. Nhân với $\hbar^2/2m_\mathrm{e} = \qty{6.10e-39}{J.m^2}$, ta được $\qty{1.13e-18}{J} = \qty{7.0}{eV}$.

*Tốc độ.* $v = \sqrt{2E_\mathrm{F}/m_\mathrm{e}} = \qty{1.6e6}{m/s}$, nửa phần trăm của tốc độ ánh sáng.

*Nhiệt độ.* $E_\mathrm{F}/k_\mathrm{B} = \qty{82000}{K}$.

*Đọc kết quả.* Một miếng đồng lạnh chứa đầy những electron phóng đi khắp nơi. Chúng không thể chậm lại, vì mọi trạng thái chậm hơn đều đã có chủ. So với $\qty{82000}{K}$ thì một căn phòng gần như ở độ không tuyệt đối. Nhiệt của căn phòng, khoảng $\qty{0.03}{eV}$, chỉ chạm tới các electron trong lớp mỏng trên cùng. Mọi electron khác không tìm thấy trạng thái trống nào ở gần. Đó là lí do các electron của kim loại hầu như không nhận nhiệt, một câu đố của thời quanh năm 1900.
:::

## Áp suất không cần nhiệt

Hãy ép miếng đồng lại. Các mức đi lên, và mọi electron đi lên theo. Việc này tốn năng lượng, nên các electron ép vào thành hộp. Năng lượng trung bình của một electron là $\frac35E_\mathrm{F}$, và áp suất là
$$ p = \frac25\,n_\mathrm{e}\,E_\mathrm{F} . $$ {#eq:idp-pressure}
Bạn sẽ suy ra cả hai trong @exr:idp-sea-pressure. Với đồng, $p = \qty{3.8e10}{Pa}$, bằng gần 400 000 lần áp suất của không khí. Bạn không nhận ra nó, vì lực hút của các ion giữ nó lại. Nhưng nó góp phần lớn vào việc một đồng xu không lún xuống khi bạn ấn lên.

Có những nơi mà áp suất này phải làm một việc nặng nhọc hơn. Khi một ngôi sao như Mặt Trời đã đốt hết nhiên liệu, không còn nhiệt nào chống đỡ nó nữa. Nó co lại cho đến khi các electron của nó bị xếp dày đến mức chúng chống lại. Năm 1926, Ralph Fowler nhận ra rằng điều này cứu ngôi sao [@fowler1926]. Kết quả là một sao lùn trắng, một biển electron lạnh lớn cỡ một hành tinh.

::: figure fig:idp-dwarf {fig=q2-10-dwarf width=1}
(a) Sirius B, một sao lùn trắng, bên cạnh Trái Đất, vẽ đúng tỉ lệ. Ngôi sao này có khối lượng của Mặt Trời. (b) Bán kính của sao lùn trắng theo khối lượng. Đường cong suy ra từ @eq:idp-sea với các electron chậm, và điểm là Sirius B theo số đo [@bond2017].
:::

Nó lớn bao nhiêu? Năng lượng của các electron thay đổi như $M^{5/3}/R^2$, còn năng lượng hấp dẫn như $-M^2/R$. Giống như với nguyên tử hiđrô (@eq:hyd-size), tổng của chúng có một điểm thấp nhất. Trong @exr:idp-dwarf, bạn sẽ tìm được
$$ R \propto M^{-1/3} . $$
Một sao lùn trắng nặng hơn thì *nhỏ hơn*. Với ngôi sao đi cùng Sirius, nặng bằng 1,02 Mặt Trời, phép tính cho $\qty{7200}{km}$. Bán kính đo được là $\qty{5600}{km}$, nhỏ hơn bán kính Trái Đất một chút. Sự chênh lệch này có lí do. Ở mật độ như thế, những electron nhanh nhất đến gần tốc độ ánh sáng, và khi ấy chúng chống lại yếu hơn công thức của ta nói. Trên 1,4 lần khối lượng Mặt Trời, chúng không giữ nổi ngôi sao nữa, như Subrahmanyan Chandrasekhar đã tìm ra [@chandrasekhar1931; @chandrasekhar1935]. Tập A1 theo tiếp câu chuyện này, và tập A2 kể điều gì đến sau đó.

Một dấu trừ đã đưa ta từ hai electron đến bảng các nguyên tố và đến chặng cuối của một ngôi sao. T2 đổ đầy biển electron ở mọi nhiệt độ, và C1 đưa thêm các ion của kim loại vào.

::: check chk:idp-sea
1. Hai miếng đồng được nối thành một miếng lớn gấp đôi. Điều gì xảy ra với $N$, với $n_\mathrm{e}$ và với $E_\mathrm{F}$?
2. Kim loại natri có $\qty{2.5e28}{m^{-3}}$ electron tự do. Hãy tìm $E_\mathrm{F}$ từ giá trị của đồng.
3. Một ngôi sao làm bằng những boson lạnh có được chống đỡ theo cách ấy không?
:::
