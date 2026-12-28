---
title: Tải điểm
source: content/F4-mathematical-methods-for-physics-ii/11-green/01-grn-string.md
source_hash: "0c362c04"
translator: agent
reviewed_by: ""
---

Một sợi dây treo một túi là bài toán có tải đơn giản nhất, và chính nó giải được mọi bài toán khác. Mục này tìm dáng của sợi dây từ các lực tại túi. Sau đó mục này chỉ ra vì sao dáng của dây dưới một tải bất kì là tổng của những dáng như thế, rồi dùng tổng ấy để tìm độ võng của một sợi dây dưới trọng lượng của chính nó và của một đường dây điện.

## Hình lều

Cho một sợi dây dài $L$ căng giữa hai cái đinh với lực căng $F_\mathrm{T}$, và gọi $u(x)$ là khoảng dây võng xuống dưới đường thẳng nối hai đinh, ở khoảng cách $x$ tính từ đinh bên trái. Một túi có trọng lượng $F$ treo tại $x = x'$. Mọi chỗ khác trên dây không có tải. Một đoạn dây không có tải chỉ chịu hai lực kéo của phần dây hai bên nó, và hai lực ấy phải cân bằng nhau. Vì vậy mỗi đoạn đều thẳng, và sợi dây gồm hai đoạn thẳng đi từ hai đinh tới túi (@fig:grn-forces).

Túi quyết định hai đoạn dốc đến mức nào. Gọi $d$ là độ sâu của dây ngay dưới túi. Khi đó đoạn bên trái có độ dốc $d/x'$ và đoạn bên phải có độ dốc $d/(L - x')$. Mỗi đoạn kéo túi bằng lực căng $F_\mathrm{T}$ hướng dọc theo chính nó. Khi độ dốc nhỏ, thành phần hướng lên của mỗi lực kéo bằng $F_\mathrm{T}$ nhân với độ dốc, và hai thành phần hướng lên ấy đỡ lấy túi:
$$ F_\mathrm{T}\left(\frac{d}{x'} + \frac{d}{L - x'}\right) = F , \qquad d = \frac{F}{F_\mathrm{T}}\,\frac{x'(L - x')}{L} . $$ {#eq:grn-tent-depth}
Độ võng lớn nhất khi túi ở chính giữa, bằng $FL/(4F_\mathrm{T})$, và giảm về không khi túi dời dần tới một đinh.

::: figure fig:grn-forces {fig=f4-11-forces width=1}
Các lực tại túi. (a) Sợi dây treo một túi tại $x'$ gồm hai đoạn thẳng. Tại túi, hai đoạn kéo bằng lực căng $F_\mathrm{T}$ dọc theo chính chúng (mũi tên màu nhấn), còn trọng lượng $F$ kéo xuống. Thành phần hướng lên của hai lực kéo đỡ lấy trọng lượng. (b) Độ dốc $u'$ của dây theo $x$: bằng $d/x'$ ở bên trái và $-d/(L - x')$ ở bên phải, và giảm đột ngột một lượng $F/F_\mathrm{T}$ tại túi.
:::

Phương trình của sợi dây cũng cho cùng kết quả ấy. Xét một đoạn ngắn giữa $x$ và $x + \Delta x$ mang tải $w\,\Delta x$, với $w$ tính bằng niutơn trên mét. Phần dây phía sau đầu bên phải kéo đoạn ấy xuống bằng $F_\mathrm{T}\,u'(x + \Delta x)$, còn phần dây phía sau đầu bên trái kéo nó lên bằng $F_\mathrm{T}\,u'(x)$, vì $u$ được đo theo chiều hướng xuống. Hiệu của hai lực kéo đỡ lấy tải, và khi $\Delta x$ nhỏ dần
$$ -F_\mathrm{T}\,u'' = w(x) , \qquad u(0) = u(L) = 0 . $$ {#eq:grn-cord}
Đây là dạng dừng của dây đàn ở Chương 6, có thêm tải. Một cái túi là một tải không có chiều dài, $w = F\,\delta(x - x')$. Ở xa túi $u'' = 0$, nên ở đó dây thẳng. Lấy tích phân @eq:grn-cord trên một khoảng ngắn quanh $x'$. Vế trái cho độ thay đổi của độ dốc, còn vế phải cho $F$:
$$ u'(x'^+) - u'(x'^-) = -\frac{F}{F_\mathrm{T}} . $$ {#eq:grn-kink}
Tại túi sợi dây liền nét, nhưng độ dốc của nó giảm đột ngột một lượng $F/F_\mathrm{T}$. Đó lại chính là sự cân bằng lực ở @fig:grn-forces, chỉ có điều được đọc từ các độ dốc.

Chia dáng của dây cho $F/F_\mathrm{T}$. Phần còn lại chỉ phụ thuộc vào chỗ treo túi và chỗ ta nhìn. Gọi $x_<$ là số nhỏ hơn và $x_>$ là số lớn hơn trong hai số $x$ và $x'$, phần ấy là
$$ G(x, x') = \frac{x_<\,(L - x_>)}{L} , \qquad -\frac{\partial^2 G}{\partial x^2} = \delta(x - x') , \qquad G(0, x') = G(L, x') = 0 . $$ {#eq:grn-string}
Nó tăng theo $x(L - x')/L$ kể từ đinh bên trái, và giảm theo $x'(L - x)/L$ về đến đinh bên phải. Hai đường thẳng gặp nhau ở độ cao $x'(L - x')/L$ tại $x = x'$, và ở đó độ dốc giảm một lượng $(L - x')/L + x'/L = 1$. Đây là **đáp ứng với tải điểm**: dáng mà một tải đơn vị đặt tại $x'$ tạo ra cho sợi dây, ở đây tính theo đơn vị $F/F_\mathrm{T}$. Nó là hàm Green của sợi dây, và dáng của dây dưới túi là $u = (F/F_\mathrm{T})\,G(x, x')$ (@fig:grn-tents).

::: example ex:grn-quarter (Một túi ở một phần tư chiều dài)
Sợi dây chun ở @fig:grn-opening dài \qty{1.20}{m}, lực căng \qty{6.0}{N}. Một túi \qty{50}{g} treo tại $x' = \qty{30}{cm}$. Dây võng xuống bao nhiêu ngay dưới túi, và bao nhiêu ở chính giữa?

*Ước lượng.* Nếu ở chính giữa, túi sẽ kéo dây xuống $FL/(4F_\mathrm{T})$. Trọng lượng là $F = \qty{0.050}{kg}\times\qty{9.81}{m/s^2} = \qty{0.49}{N}$, nên độ võng ấy vào khoảng $0{,}49\times 1{,}2/24$ mét, gần \qty{25}{mm}. Túi ở gần một đinh hơn thì kéo dây xuống ít hơn, nên độ võng dưới túi nhỏ hơn con số đó một chút.

*Lời giải.* Theo @eq:grn-tent-depth, độ võng dưới túi là
$$ d = \frac{\qty{0.4905}{N}}{\qty{6.0}{N}}\times\frac{\qty{0.30}{m}\times\qty{0.90}{m}}{\qty{1.20}{m}} = \qty{18.4}{mm} . $$
Điểm giữa, $x = \qty{60}{cm}$, nằm bên phải túi. Ở đó $G = x'(L - x)/L = \qty{0.15}{m}$, nên dây võng xuống $(0{,}4905/6{,}0)\times\qty{0.15}{m} = \qty{12.3}{mm}$.

*Kiểm tra.* Đoạn bên trái có độ dốc $\qty{18.4}{mm}/\qty{30}{cm} = 0{,}061$, còn đoạn bên phải $0{,}020$. Cả hai đều nhỏ, đúng như mô hình đòi hỏi. Lực kéo lên của chúng là $\qty{6.0}{N}\times 0{,}061 = \qty{0.368}{N}$ và \qty{0.123}{N}, cộng lại đúng bằng trọng lượng \qty{0.49}{N}. Đoạn bên trái dốc hơn nên đỡ ba phần tư túi. Đinh nào gần túi hơn thì gánh phần lớn trọng lượng hơn.
:::

::: figure fig:grn-tents {fig=f4-11-tents width=1 interactive=grn-loads}
Hàm Green @eq:grn-string của một sợi dây dài $L$, vẽ hướng xuống như dây treo thật. (a) Các hình lều ứng với một tải đơn vị tại $x' = L/4$, $L/2$ và $3L/4$. Các đỉnh lều nằm trên parabol $x'(L - x')/L$ (chấm chấm), tức độ sâu ngay dưới tải. (b) Sợi dây treo hai túi tại $L/4$ và $2L/3$ (màu nhấn) và hình lều của từng túi (nét đứt), cộng lại thành sợi dây. Trong hình động, hãy đặt tối đa ba túi lên dây và chọn khối lượng của chúng. Sợi dây là tổng các hình lều của chúng.
:::

## Hai túi và dãy cú hích

Vì sao hình lều giải được bài toán có hai túi? Vì @eq:grn-cord là tuyến tính. Nếu $u_1$ là dáng của dây dưới tải $w_1$ và $u_2$ là dáng dưới tải $w_2$, thì $-F_\mathrm{T}(u_1 + u_2)'' = w_1 + w_2$. Tổng này bằng không ở hai đinh, nên nó là dáng của dây dưới cả hai tải. Điều này đúng chừng nào lực căng không đổi theo tải và các độ dốc còn nhỏ. Khi đó mỗi túi kéo dây xuống theo hình lều của riêng nó, bất kể các túi khác ra sao.

Với hai túi ở @fig:grn-opening, tại \qty{30}{cm} và \qty{80}{cm}, dây ở túi thứ nhất võng xuống \qty{18.4}{mm} của chính túi ấy cộng thêm $(0{,}4905/6{,}0)\times G(0{,}30; 0{,}80) = \qty{8.2}{mm}$ do túi thứ hai, tổng cộng \qty{26.6}{mm}. Ở túi thứ hai, dây võng $\qty{21.8}{mm} + \qty{8.2}{mm} = \qty{30.0}{mm}$. Giữa hai túi và phía ngoài chúng, dây lại thẳng, vì tổng của các đoạn thẳng là một đoạn thẳng. Một tải trải dọc sợi dây cũng chẳng khác gì. Hãy cắt nó thành những lát mỏng. Lát nằm giữa $x'$ và $x' + \mathrm{d}x'$ là một túi có trọng lượng $w(x')\,\mathrm{d}x'$, và hình lều của nó là $w(x')\,\mathrm{d}x'\,G(x, x')/F_\mathrm{T}$. Sợi dây cộng các hình lều của mọi lát lại (@fig:grn-row):
$$ u(x) = \frac{1}{F_\mathrm{T}}\int_0^L G(x, x')\,w(x')\,\mathrm{d}x' . $$ {#eq:grn-string-response}
Đây chính là dãy cú hích của Chương 4, @eq:dlt-convolution, chỉ có điều được trải dọc sợi dây thay vì dọc theo thời gian. Một dáng duy nhất, tìm một lần, cho đáp số của mọi tải.

::: figure fig:grn-row {fig=f4-11-row width=1}
Một tải trải đều dọc sợi dây, xem như một dãy tải điểm. (a) Tải được cắt thành tám lát, mỗi lát là một túi nhỏ đặt ở giữa lát, cùng hình lều của từng lát (nét mảnh). (b) Tổng của tám hình lều (chấm màu nhấn ở các đỉnh) đặt cạnh parabol $wx(L - x)/2F_\mathrm{T}$ của @eq:grn-sag (nét mảnh). Các đỉnh nằm sâu hơn parabol, cùng một lượng $wh^2/8F_\mathrm{T}$ với các lát rộng $h = L/8$, bằng $1/64$ độ võng ở giữa. Lát hẹp đi một nửa thì khoảng cách ấy nhỏ đi bốn lần.
:::

Với một tải như nhau ở mọi chỗ, $w(x') = w$, tích phân tách làm hai tại $x' = x$. Bên trái $x$, hình lều là $x'(L - x)/L$, còn bên phải là $x(L - x')/L$:
$$ u(x) = \frac{w}{F_\mathrm{T}L}\left[(L - x)\int_0^x x'\,\mathrm{d}x' + x\int_x^L (L - x')\,\mathrm{d}x'\right] = \frac{w\,x(L - x)}{2F_\mathrm{T}} . $$ {#eq:grn-sag}
Đó là một parabol có độ võng $wL^2/(8F_\mathrm{T})$ ở chính giữa. Thay nó vào @eq:grn-cord, ta được $-F_\mathrm{T}u'' = w$, đúng như phải thế. Bản thân sợi dây chun nặng khoảng \qty{4}{g} mỗi mét, nên $w = \qty{0.039}{N/m}$ và độ võng của nó là $\qty{0.039}{N/m}\times(\qty{1.20}{m})^2/(8\times\qty{6.0}{N}) = \qty{1.2}{mm}$. Con số đó nhỏ so với \qty{18}{mm} của một túi, nên có thể bỏ qua trọng lượng của chính sợi dây.

::: example ex:grn-power-line (Độ võng của một đường dây điện)
Một đường dây cao thế treo giữa hai cột cách nhau \qty{300}{m}. Dây dẫn của nó thuộc loại thông dụng có tên Drake, gồm các sợi thép bên trong các sợi nhôm, khối lượng \qty{1.628}{kg} mỗi mét. Dây được căng với lực \qty{28}{kN}, bằng một phần năm lực làm đứt nó. Ở giữa khoảng cột, dây võng xuống bao nhiêu?

*Ước lượng.* Cả khoảng dây nặng chừng $1{,}6\times 10\times 300 = \qty{4800}{N}$. Nếu treo trọng lượng ấy thành một túi ở chính giữa, theo @eq:grn-tent-depth nó sẽ kéo điểm giữa xuống $\qty{4800}{N}\times\qty{300}{m}/(4\times\qty{28}{kN}) \approx \qty{13}{m}$. Trọng lượng thật trải dọc khoảng dây, và những phần gần cột kéo điểm giữa xuống ít hơn, nên độ võng nhỏ hơn, có lẽ chỉ một nửa.

*Lời giải.* Tải là $w = \qty{1.628}{kg/m}\times\qty{9.81}{m/s^2} = \qty{15.97}{N/m}$. Theo @eq:grn-sag, độ võng là
$$ \frac{wL^2}{8F_\mathrm{T}} = \frac{\qty{15.97}{N/m}\times(\qty{300}{m})^2}{8\times\qty{28000}{N}} = \qty{6.42}{m} . $$
Đúng bằng một nửa ước lượng: một trọng lượng trải dọc khoảng dây kéo điểm giữa xuống chỉ bằng một nửa so với khi cùng trọng lượng ấy dồn cả vào điểm giữa.

*Kiểm tra.* Tại cột, độ dốc của dây là $4s/L = 0{,}086$, vẫn nhỏ, nên parabol vẫn dùng được. Dáng chính xác của một sợi cáp treo là đường dây xích, có độ võng $(F_\mathrm{T}/w)\bigl(\cosh(wL/2F_\mathrm{T}) - 1\bigr) = \qty{6.421}{m}$. Con số này chỉ lớn hơn parabol \qty{4}{mm} (@fig:grn-sag). Vào ngày nóng, kim loại dài ra, lực căng giảm, và dây võng nhiều hơn.
:::

::: figure fig:grn-sag {fig=f4-11-sag width=1}
Đường dây điện ở @ex:grn-power-line. (a) Khoảng cột \qty{300}{m} vẽ đúng tỉ lệ, với độ võng \qty{6.42}{m} ở giữa: dây trông gần như thẳng. (b) Cũng đường dây ấy với chiều cao vẽ lớn gấp hai mươi lần: parabol của @eq:grn-sag (màu nhấn) và đường dây xích (nét đứt), ở giữa cách nhau \qty{4}{mm}, quá gần để phân biệt.
:::

::: check chk:grn-string
1. Một túi \qty{100}{g} treo ở chính giữa sợi dây của @ex:grn-quarter. Điểm giữa võng xuống bao nhiêu? Các độ dốc có còn nhỏ không?
2. Vì sao sợi dây thẳng giữa hai túi, dù cả hai túi đều kéo nó?
3. Một sợi dây dài \qty{1.20}{m}, lực căng \qty{6.0}{N}, mang một tải trải đều, và điểm giữa của nó võng \qty{5.0}{mm}. Tải ấy bằng bao nhiêu gam mỗi mét?
:::
