---
title: "Thí nghiệm: con lắc Wilberforce"
source: content/M3-analytical-mechanics/06-small-oscillations/07-sml-wilberforce-lab.md
source_hash: "239be36a"
translator: agent:m1ch12
reviewed_by: ""
---

M2 đã cho thấy một quả nặng trên lò xo xoắn ốc đổi dao động nảy lấy chuyển động quay rồi đổi ngược lại (@fig:cpl-wilberforce). Sự trao đổi đó là phách giữa hai mode, và các con vít trên quả nặng quyết định nó diễn ra nhanh tới đâu và trọn vẹn tới đâu. Với hàm Lagrange của chương này, phách trở thành một con số. Một phép đo tại điểm chỉnh khớp xác định hệ số liên kết. Sau đó có thể dự đoán và kiểm tra phách ở mọi vị trí đặt khác. Thí nghiệm này dựng con lắc từ một lò xo mềm và một quả nặng khoảng \qty{100}{g}, chỉnh khớp nó, và đo thời gian của phách.

::: figure fig:sml-wilberforce {fig=m3-06-wilberforce width=1}
Con lắc của thí nghiệm. (a) Một quả nặng nhỏ gọn khoảng \qty{100}{g} treo trên một lò xo mềm từ một cán chổi. Một thanh ren xuyên ngang qua quả nặng, mỗi bên có một cặp đai ốc khóa chặt ở khoảng cách $r$ tính từ trục. Quả nặng nảy một đoạn $z$ và quay một góc $\theta$. (b) Chỉnh chuyển động quay, tính cho quả nặng trong bài: $1/\omega_\theta^2$ tăng theo một đường thẳng theo $r^2$. Nó gặp mức $1/\omega_z^2$ của dao động nảy tại $r = \qty{3.44}{cm}$.
:::

## Hai mode

Quả nặng có hai tọa độ, độ cao $z$ tính từ vị trí đứng yên và góc quay $\theta$ (@fig:sml-wilberforce). Lò xo xoắn ốc khi giãn ra cũng xoắn đi một chút, nên thế năng có một số hạng chứa tích $z\theta$. Với các chuyển động nhỏ,

$$ \mathcal{L} = \tfrac12 m\dot z^2 + \tfrac12 I\dot\theta^2 - \tfrac12 kz^2 - \tfrac12 k_\theta\theta^2 - \tfrac12\epsilon\,z\theta , $$ {#eq:sml-wilberforce}

trong đó $k$ và $k_\theta$ là độ cứng của lò xo đối với sự giãn và đối với sự xoắn. $I$ là mômen quán tính của quả nặng đối với trục, và $\epsilon$ là hệ số liên kết. Hệ số liên kết nằm trong $\mathsf{K}$. Ma trận khối lượng là ma trận chéo, nhưng các phần tử $m$ và $I$ của nó thậm chí không cùng đơn vị. Đổi tỉ lệ các tọa độ thành $\sqrt m\,z$ và $\sqrt I\,\theta$, như F3 đã làm với $\mathsf{M}^{-1/2}$ (@eq:eig-mass-weighted). Ma trận khối lượng trở thành ma trận đơn vị, và ma trận độ cứng trở thành

$$ \begin{pmatrix} \omega_z^2 & \beta \\ \beta & \omega_\theta^2 \end{pmatrix} , \qquad \omega_z^2 = \frac{k}{m} , \quad \omega_\theta^2 = \frac{k_\theta}{I} , \quad \beta = \frac{\epsilon}{2\sqrt{mI}} . $$

Đây là ma trận của hiện tượng [[avoided-crossing|tránh giao cắt]] trong M2, @eq:cpl-avoided, với $\beta$ thay cho $\Omega_\mathrm{c}^2$. Hai mode của nó có

$$ \omega_\pm^2 = \bar\omega^2 \pm \sqrt{\Delta^2 + \beta^2} , \qquad \bar\omega^2 = \frac{\omega_z^2 + \omega_\theta^2}{2} , \quad \Delta = \frac{\omega_z^2 - \omega_\theta^2}{2} . $$ {#eq:sml-wilberforce-modes}

Cho quả nặng nảy mà không quay. Cả hai mode cùng khởi động, và chuyển động tạo phách như trong @sec:sml-normal-coordinates, với chu kì phách $T_\mathrm{b} = 2\pi/(\omega_+ - \omega_-)$. Trong mặt phẳng đã đổi tỉ lệ, hai dạng là hai trục bị quay đi một góc $\phi$, với $\tan 2\phi = \beta/\Delta$. Một độ nảy có độ lớn đơn vị gồm $\cos\phi$ của một dạng và $\sin\phi$ của dạng kia. Chuyển động quay mà nó tạo ra là $\sin\phi\cos\phi\,(\cos\omega_-t - \cos\omega_+t)$, có giá trị lớn nhất là $\sin 2\phi$. Bình phương của giá trị này là tỉ phần năng lượng lớn nhất truyền tới chuyển động quay:

$$ \frac{\beta^2}{\beta^2 + \Delta^2} . $$ {#eq:sml-share}

Công thức này rất sát khi liên kết yếu, $\beta \ll \bar\omega^2$, và mọi lò xo thật đều như vậy. Tại điểm chỉnh khớp, $\Delta = 0$, tỉ phần bằng một, và chu kì phách là $T_\mathrm{b} \approx 2\pi\bar\omega/\beta$. Ra xa điểm chỉnh khớp, tỉ phần giảm và phách nhanh lên. Phách nhanh hơn thì chuyển được ít năng lượng hơn.

::: example ex:sml-wilberforce-detune (Lệch điểm chỉnh khớp 2 phần trăm)
*Bài toán.* Một quả nặng $m = \qty{0.10}{kg}$ treo trên một lò xo có $k = \qty{5.0}{N/m}$. Khi được chỉnh khớp cẩn thận, nó tạo phách với $T_\mathrm{b} = \qty{20.0}{s}$. Sau đó các đai ốc được dời đi sao cho $\omega_\theta$ thấp hơn $\omega_z$ 2,0 phần trăm. Tìm chu kì phách mới và tỉ phần năng lượng lớn nhất truyền tới chuyển động quay.

*Lời giải.* $\omega_z^2 = k/m = \qty{50.0}{s^-2}$ và $\omega_z = \qty{7.071}{rad/s}$. Tại điểm chỉnh khớp, $\omega_\pm = \sqrt{\omega_z^2 \pm \beta}$, và $\omega_+ - \omega_- = 2\pi/T_\mathrm{b} = \qty{0.3142}{rad/s}$. Khi liên kết yếu, hiệu này bằng $\beta/\omega_z$, nên $\beta = (\qty{0.3142}{rad/s})(\qty{7.071}{rad/s}) = \qty{2.22}{s^-2}$.

Khi lệch khỏi điểm chỉnh khớp, $\omega_\theta = 0{,}98\,\omega_z = \qty{6.930}{rad/s}$ và $\omega_\theta^2 = \qty{48.02}{s^-2}$. Vậy $\bar\omega^2 = \qty{49.01}{s^-2}$, $\Delta = \qty{0.990}{s^-2}$, và $\sqrt{\Delta^2 + \beta^2} = \qty{2.432}{s^-2}$. Khi đó $\omega_+ = \sqrt{\qty{51.44}{s^-2}} = \qty{7.172}{rad/s}$ và $\omega_- = \sqrt{\qty{46.58}{s^-2}} = \qty{6.825}{rad/s}$. Hiệu của chúng là \qty{0.347}{rad/s}, và $T_\mathrm{b} = \qty{18.1}{s}$. Theo @eq:sml-share, tỉ phần là $4{,}93/(4{,}93 + 0{,}98) = 0{,}83$.

Sai số 2 phần trăm khi chỉnh khớp làm phách ngắn đi 10 phần trăm, và chuyển động quay nhận nhiều nhất năm phần sáu năng lượng. Dao động nảy không bao giờ dừng hẳn. Ở mỗi phách, nó giữ lại $\Delta/\sqrt{\Delta^2 + \beta^2} = 0{,}41$ biên độ ban đầu.

*Kiểm tra.* Giải các phương trình của @eq:sml-wilberforce bằng máy tính, bắt đầu từ một dao động nảy thuần túy. Tỉ phần lớn nhất ở chuyển động quay là 0,82, sát với công thức. Với $\Delta = 0$, cùng các số đó cho lại $T_\mathrm{b} = \qty{20.0}{s}$.
:::

## Chỉnh chuyển động quay

Các đai ốc quyết định $I$. Chúng được lắp thành từng cặp, hai đai ốc vặn chặt vào nhau để chúng không thể bò dọc theo thanh. Mỗi cặp khối lượng $m_\mathrm{nut}$ ở khoảng cách $r$ tính từ trục góp thêm $m_\mathrm{nut}r^2$. Gọi $I_0$ là phần của quả nặng và thanh ren, khi đó $I = I_0 + 2m_\mathrm{nut}r^2$ và

$$ \frac{1}{\omega_\theta^2} = \frac{I_0 + 2m_\mathrm{nut}r^2}{k_\theta} . $$

Đồ thị của $1/\omega_\theta^2$ theo $r^2$ là một đường thẳng (@fig:sml-wilberforce b). Điểm chỉnh khớp là nơi đường đó gặp mức $1/\omega_z^2$. Thanh ren đóng góp nhiều hơn quả nặng. Một quả nặng bằng thép \qty{85}{g}, đường kính \qty{16}{mm}, có $\tfrac12 mR^2 = \qty{2.7e-6}{kg.m^2}$. Một thanh ren \qty{4}{mm} dài \qty{10}{cm} nặng \qty{7.8}{g} và có $mL^2/12 = \qty{6.5e-6}{kg.m^2}$. Vậy $I_0 = \qty{9.2e-6}{kg.m^2}$, và một cặp đai ốc cỡ đó có $m_\mathrm{nut} = \qty{1.6}{g}$. Một lò xo thép có đường kính trung bình $D$ có $k_\theta \approx 0{,}325\,D^2k$. Với $D = \qty{20}{mm}$ và $k = \qty{5.0}{N/m}$, giá trị đó là $k_\theta = \qty{6.5e-4}{N.m}$, đòi hỏi $I = k_\theta/\omega_z^2 = \qty{1.3e-5}{kg.m^2}$. Khi đó điểm chỉnh khớp ở $r = \qty{3.44}{cm}$. Như vậy còn chỗ ở cả hai phía, vì các cặp vặn sát vào nằm ở \qty{1.1}{cm} và đầu thanh ở \qty{5}{cm}. Khi các cặp vặn sát vào, $\omega_\theta$ cao hơn $\omega_z$ 16 phần trăm và $\Delta$ gấp bốn lần $\beta$, nên chuyển động quay chỉ nhận 6 phần trăm năng lượng. Thay đổi 2 phần trăm của $\omega_\theta$ là thay đổi 4 phần trăm của $I$, ở đây là dời các đai ốc \qty{2.4}{mm}. Trên thanh có bước ren \qty{0.7}{mm}, đó là hơn ba vòng vặn của mỗi cặp.

Chuyển động quay đủ lớn để quay phim. Một độ nảy \qty{3}{cm} chứa $\tfrac12 kz^2 = \qty{2.25}{mJ}$. Nếu truyền trọn cho chuyển động quay, năng lượng đó làm quả nặng quay tới $\sqrt{2\times\qty{2.25}{mJ}/k_\theta} = \qty{2.63}{rad}$, khoảng $150^\circ$. Một điện thoại gắn trên quả nặng sẽ ghi được cả hai chuyển động bằng các cảm biến của nó. Nhưng mômen quán tính của nó, gần \qty{4e-4}{kg.m^2}, gấp ba mươi lần mức mà lò xo này chỉnh khớp được ở dao động nảy này. Vì vậy thí nghiệm quay phim quả nặng.

::: lab lab:sml-wilberforce (Con lắc Wilberforce) {kind=home kit=extras}
*Mục tiêu.* Dựng một con lắc Wilberforce và chỉnh khớp chuyển động quay với dao động nảy của nó. Đo chu kì phách tại điểm chỉnh khớp và tại ba vị trí đặt đai ốc khác. Kiểm tra @eq:sml-wilberforce-modes và @eq:sml-share với hệ số liên kết tìm được tại điểm chỉnh khớp.

*Dụng cụ.* Một lò xo xoắn ốc mềm đường kính khoảng \qty{20}{mm}, giãn khoảng \qty{20}{cm} khi treo \qty{100}{g}, tức $k$ gần \qty{5}{N/m}. Lò xo hẹp hơn không thể chỉnh khớp với quả nặng này. Một thanh tròn bằng thép hoặc đồng thau đường kính \qty{16}{mm}, dài khoảng \qty{5}{cm}, có một lỗ \qty{4}{mm} khoan ngang qua giữa. Một thanh ren \qty{4}{mm} dài \qty{10}{cm}, kèm bốn đai ốc vừa với nó. Một cán chổi, hai cái ghế, băng dính, thước kẻ, cân nhà bếp và đồng hồ bấm giờ. Một điện thoại trên giá đỡ, và một máy tính có Tracker hoặc một trình phát xem được từng khung hình.

*Các bước.*

1. Đặt cán chổi ngang qua lưng hai cái ghế. Treo lò xo vào cán chổi và treo quả nặng vào lò xo, với thanh ren xuyên qua quả nặng và nằm cân giữa. Dán một lá cờ bằng băng dính vào một đầu thanh.
2. Vặn hai đai ốc vào mỗi nửa thanh và khóa chặt mỗi cặp bằng cách vặn hai đai ốc của nó ép chặt vào nhau. Từ đây chỉ dời mỗi cặp như một khối. Vặn cả hai cặp vào sát quả nặng. Kéo quả nặng xuống \qty{2}{cm} rồi thả ra mà không quay. Bấm giờ 20 dao động nảy và tìm $\omega_z$. Ở xa điểm chỉnh khớp, dao động nảy vẫn chỉ là dao động nảy.
3. Quay quả nặng khoảng $90^\circ$ rồi thả ra mà không nảy. Bấm giờ 20 dao động quay và tìm $\omega_\theta$. Lặp lại với cả hai cặp ở bốn khoảng cách $r$ tính từ trục, như nhau ở hai bên, chọn xa điểm chỉnh khớp, ví dụ 1,5; 2,0; 2,5 và \qty{4.6}{cm}. Ở đó chuyển động quay vẫn chỉ là chuyển động quay và bấm giờ được.
4. Vẽ đồ thị $1/\omega_\theta^2$ theo $r^2$ và kẻ đường thẳng. Đọc giá trị $r$ tại đó đường thẳng gặp mức $1/\omega_z^2$. Đặt cả hai cặp ở đó.
5. Kéo quả nặng xuống \qty{3}{cm} rồi thả ra. Quay phim nó từ bên cạnh trong hai phút. Tìm các thời điểm dao động nảy nhỏ nhất, và lấy $T_\mathrm{b}$ từ ba hoặc bốn phách đầu tiên. Tìm $\beta$ từ $T_\mathrm{b}$ với $\Delta = 0$.
6. Dời cả hai cặp ra xa trục thêm \qty{2}{mm}, rồi tới vị trí \qty{3}{mm} phía trong điểm chỉnh khớp, rồi tới vị trí \qty{5}{mm} phía ngoài điểm đó. Gần điểm chỉnh khớp, chuyển động quay cũng tạo phách và không bấm giờ được. Vì vậy ở mỗi vị trí đặt, đọc $\omega_\theta$ từ đường thẳng của bước 4 tại giá trị $r$ mới. Dự đoán $T_\mathrm{b}$ và tỉ phần năng lượng từ $\beta$, rồi quay phim phách. Đọc độ nảy nhỏ nhất dưới dạng một phần của độ nảy ban đầu.

::: safety
Treo quả nặng cách sàn không quá \qty{50}{cm}, phía trên một cái đệm hoặc một tấm thảm mềm, phòng khi nó tuột khỏi cán chổi. Đảm bảo hai cái ghế không thể trượt ra xa nhau. Không kéo giãn lò xo quá hai lần độ giãn khi treo, nếu không nó sẽ bị biến dạng vĩnh viễn.
:::
:::

## Kết quả dự kiến

::: figure fig:sml-exchange {fig=m3-06-exchange interactive=sml-wilberforce width=1}
Phách của @ex:sml-wilberforce-detune, tính bằng máy. (a) Dao động nảy của quả nặng trong \qty{40}{s}. Khi đã chỉnh khớp, nó dừng lại ở mỗi phách \qty{20.0}{s}. Khi $\omega_\theta$ thấp hơn 2 phần trăm, nó tạo phách sau mỗi \qty{18.1}{s} và giữ lại 0,41 biên độ ban đầu. (b) Chu kì phách và tỉ phần năng lượng lớn nhất truyền tới chuyển động quay, theo $\omega_\theta/\omega_z$, với $\beta = \qty{2.22}{s^-2}$.
:::

Các đồ thị của bạn sẽ trông giống @fig:sml-exchange (a). Tại điểm chỉnh khớp, dao động nảy tắt hẳn rồi quay lại, trong khi lá cờ trên thanh quay vòng rồi quay về. Ra xa điểm đó, dao động nảy chỉ giảm bớt. Trong hình (b), cả hai đường đều đạt cực đại tại điểm chỉnh khớp và phẳng ở đó. Vì vậy sai số nhỏ của các đai ốc hầu như không ảnh hưởng tại điểm chỉnh khớp, và chu kì phách đo ở đó cho $\beta$ khá chính xác. Tỉ phần giảm còn một nửa khi $\Delta = \beta$, tức khi $\omega_\theta$ lệch khỏi $\omega_z$ khoảng 4,4 phần trăm.

Trong phiên bản động của @fig:sml-exchange, bạn đặt $\omega_\theta/\omega_z$ và thời gian, rồi quan sát quả nặng, dao động nảy và chuyển động quay của nó. Chỉ tại điểm chỉnh khớp, dao động nảy mới tắt hẳn, sau \qty{10}{s}.

Một quả nặng thật mất dần dao động trong vài phút, nên hãy đọc các phách đầu tiên. Bản thân lò xo cũng có khối lượng, làm tăng cả $m$ lẫn $I$. Đó là lí do các bước đo $\omega_z$ và $\omega_\theta$ mà không bao giờ tính chúng. Nếu các chu kì phách xa điểm chỉnh khớp của bạn nằm dưới đường cong, nguyên nhân có thể là điểm chỉnh khớp đã sai ngay từ đầu. Một phách chậm mà không bao giờ làm dao động nảy tắt hẳn cũng chỉ ra điều đó.

::: check chk:sml-lab
1. Vì sao bước 2 đo $\omega_z$ khi các đai ốc vặn sát vào, xa điểm chỉnh khớp?
2. Quả nặng của bạn tạo phách sau mỗi \qty{30}{s} tại điểm chỉnh khớp, với $\omega_z = \qty{7.07}{rad/s}$. Tìm $\beta$.
3. Một con lắc tạo phách sau mỗi \qty{8}{s}, và độ nảy của nó không bao giờ giảm xuống dưới một nửa độ nảy ban đầu. Điều gì đã sai?
:::
