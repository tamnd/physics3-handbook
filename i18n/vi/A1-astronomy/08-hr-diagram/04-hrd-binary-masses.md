---
title: Cân các ngôi sao
source: content/A1-astronomy/08-hr-diagram/04-hrd-binary-masses.md
source_hash: "7b94857a"
translator: agent:m1ch12
reviewed_by: ""
---

Khối lượng của một ngôi sao quyết định nó phát ra bao nhiêu ánh sáng và sống bao lâu, vậy mà ánh sáng của nó không cho thấy khối lượng. Màu cho nhiệt độ, còn thị sai và cấp sao cho độ trưng. Khối lượng chỉ lộ ra qua lực hấp dẫn, khi một vật kéo một vật khác đi quanh một quỹ đạo. Vì thế ta cân các ngôi sao theo từng cặp. Ta cân ba loại cặp sao: những cặp ta thấy thành hai điểm, những cặp ta chỉ tách được bằng máy chụp phổ, và những cặp che khuất lẫn nhau.

## Hai ngôi sao và khối tâm của chúng

Một **sao đôi** là một cặp sao được lực hấp dẫn giữ với nhau, mỗi sao đi trên một quỹ đạo quanh khối tâm chung của chúng. Hai ngôi sao tuân theo các định luật mà M1 đã tìm ra cho Trái Đất và Mặt Trăng. Mỗi sao đi trên một elip quanh khối tâm, điểm nằm trên đường nối hai sao (M1, @sec:barycentre). Theo @eq:two-body-positions, khoảng cách của hai sao đến khối tâm luôn tỉ lệ nghịch với khối lượng của chúng. Vì thế sao nặng hơn đi trên elip nhỏ hơn:
$$ \frac{a_1}{a_2} = \frac{m_2}{m_1} , $$ {#eq:hrd-orbit-ratio}
trong đó $a_1$ và $a_2$ là bán trục lớn của hai elip. Quỹ đạo của sao này quanh sao kia cũng là một elip, với bán trục lớn $a = a_1 + a_2$. Theo @eq:two-body-relative, nó tuân theo định luật thứ ba với tổng khối lượng $m_1 + m_2$, @eq:kepler-third-law.

Các nhà thiên văn viết chu kì của một sao đôi là $P$, và ta theo họ. Trong @ex:binary-masses, M1 đo $a$ bằng đơn vị thiên văn và chu kì bằng năm. Với Trái Đất cả hai số đều bằng 1, nên $4\pi^2/(GM_\odot)$ bằng 1 trong các đơn vị này, và định luật thứ ba trở thành
$$ \frac{m_1 + m_2}{M_\odot} = \frac{(a/\qty{1}{au})^3}{(P/\qty{1}{yr})^2} . $$ {#eq:hrd-third-law}
Kích thước và chu kì của quỹ đạo tương đối cho tổng khối lượng. Kích thước của hai quỹ đạo quanh khối tâm, theo @eq:hrd-orbit-ratio, chia tổng ấy thành hai khối lượng.

## Sirius và sao đồng hành của nó

Trong một *sao đôi thị giác*, kính thiên văn cho thấy hai ngôi sao tách rời, và quỹ đạo của chúng có thể được vẽ lại qua nhiều năm. Nổi tiếng nhất là Sirius, ngôi sao sáng nhất của bầu trời đêm. Năm 1844 Friedrich Wilhelm Bessel nhận ra rằng Sirius không đi qua bầu trời với tốc độ đều. Đường đi của nó lắc lư, như thể một sao đồng hành không thấy được đang kéo nó. Năm 1862 hai người làm kính thiên văn, Alvan Graham Clark và cha ông, lần đầu tiên nhìn thấy sao đồng hành [@bond2017]. Đó là Sirius B, sao lùn trắng của @ex:hrd-sirius-b-radius.

@fig:hrd-sirius-orbit vẽ quỹ đạo của Sirius B quanh Sirius A, như Bond và cộng sự khớp nó với các phép đo trong 150 năm [@bond2017]. Mặt phẳng quỹ đạo nghiêng so với bầu trời, nên ta thấy một elip bị ép dẹt. Làm sao phân biệt nó với một quỹ đạo thật sự hẹp như thế? Một elip bị nghiêng vẫn trông như một elip, nhưng Sirius A không còn nằm ở tiêu điểm của nó. Độ lệch ấy xác định độ nghiêng, và từ đó suy ra quỹ đạo thật, với $P = \qty{50.1284}{yr}$, bán trục lớn $\qty{7.4957}{″}$ và tâm sai 0,591.

::: figure fig:hrd-sirius-orbit {fig=a1-08-sirius-orbit width=0.8}
Quỹ đạo của Sirius B quanh Sirius A trên bầu trời, từ các yếu tố quỹ đạo của Bond và cộng sự [@bond2017]. Hướng bắc ở trên và hướng đông ở bên trái, còn thanh ngang dài 5 giây cung. Các chấm đánh dấu Sirius B trong các năm ghi bên cạnh. Trong không gian nó gần Sirius A nhất vào năm 1994 và xa nhất vào năm 2019, và nó được nhìn thấy lần đầu vào năm 1862. Độ nghiêng của quỹ đạo dời các điểm gần nhất và xa nhất trên bầu trời sang năm 1993 và 2023.
:::

Chuyển động của cả hai ngôi sao quanh khối tâm cũng đã được đo, so với các sao xa trong trường nhìn. Sirius A đi trên một elip có bán trục lớn $\qty{2.4761}{″}$, còn Sirius B trên một elip có bán trục lớn $\qty{7.4957}{″} - \qty{2.4761}{″} = \qty{5.0196}{″}$ [@bond2017]. @fig:hrd-barycentre vẽ hai elip ấy. Ở mọi thời điểm hai ngôi sao nằm ở hai phía đối nhau của khối tâm, trên một đường thẳng đi qua nó.

::: figure fig:hrd-barycentre {fig=a1-08-barycentre width=0.8}
Sirius A và Sirius B trên quỹ đạo của chúng quanh khối tâm, dấu chữ thập, với các yếu tố quỹ đạo của Bond và cộng sự [@bond2017]. Mỗi đường nối vị trí của hai ngôi sao ở cùng một thời điểm và đi qua khối tâm. Sirius A đi trên elip nhỏ hơn vì nó là ngôi sao nặng hơn.
:::

::: example ex:hrd-sirius-mass (Khối lượng của Sirius)
Quỹ đạo tương đối của Sirius B có bán trục lớn $\qty{7.4957}{″}$ và chu kì $P = \qty{50.1284}{yr}$. Thị sai của Sirius là $\varpi = \qty{0.3789}{″} \pm \qty{0.0014}{″}$, và Sirius A đi trên một quỹ đạo $\qty{2.4761}{″}$ quanh khối tâm [@bond2017]. Hãy tìm khối lượng của mỗi ngôi sao.

Ở khoảng cách $1/\varpi$ parsec, một góc $\qty{1}{″}$ trải dài $1/\varpi$ đơn vị thiên văn, theo định nghĩa của parsec. Vậy
$$ a = \frac{\qty{7.4957}{″}}{\qty{0.3789}{″}} \times \qty{1}{au} = \qty{19.783}{au} . $$
Theo @eq:hrd-third-law,
$$ \frac{m_\mathrm{A} + m_\mathrm{B}}{M_\odot} = \frac{19.783^3}{50.1284^2} = \frac{7742.2}{2512.9} = 3.081 . $$
Theo @eq:hrd-orbit-ratio, Sirius B mang phần $a_\mathrm{A}/a = 2{,}4761/7{,}4957 = 0{,}3303$ của tổng khối lượng. Vậy $m_\mathrm{B} = 0{,}3303 \times 3{,}081\,M_\odot = 1{,}018\,M_\odot$ và $m_\mathrm{A} = 2{,}063\,M_\odot$, như Bond và cộng sự tìm được [@bond2017].

Thị sai được biết với sai số 0,37 phần trăm. Khối lượng tỉ lệ với $a^3$, tức với $\varpi^{-3}$, nên sai số của nó lớn gấp 3 lần: 1,1 phần trăm, hay $0{,}034\,M_\odot$ trên tổng. Chu kì hầu như không thêm sai số. Một sao lùn trắng nhỏ bé chứa khối lượng ngang Mặt Trời.
:::

Các con số phỏng chừng của @ex:binary-masses, $\qty{20}{au}$ và 50 năm, mô tả cùng cặp sao này [@fraknoi2022, Section 18.2]. Ít sao đôi có thể được cân theo cách này. Hai ngôi sao phải cách nhau đủ xa để được thấy thành hai, nên chu kì của chúng dài. Cần hàng chục năm đo đạc, và khoảng cách phải được biết rõ, vì khối lượng tỉ lệ với lập phương của nó.

## Sao đôi quang phổ

Phần lớn các sao đôi ở quá xa, hoặc hai sao của chúng quá gần nhau, để kính thiên văn tách được. Quang phổ của chúng tách chúng ra. Năm 1889 Edward Pickering nghiên cứu quang phổ của Mizar A, ở cán chòm Bắc Đẩu. Ông nhận thấy các vạch của nó tách đôi rồi nhập lại với một chu kì đều đặn [@fraknoi2022, Section 18.2]. Một **sao đôi quang phổ** là một sao đôi trông như một điểm sáng, có các vạch phổ dịch qua dịch lại theo chu kì của quỹ đạo. Mỗi độ dịch là hiệu ứng Doppler của @eq:spc-radial-velocity.

::: derivation der:hrd-sb-mass (Khối lượng từ hai đường cong vận tốc)
Xét các quỹ đạo tròn. Cho mặt phẳng quỹ đạo hợp với mặt phẳng bầu trời độ nghiêng $i$, với $i = \qty{90}{°}$ khi ta nhìn quỹ đạo từ cạnh bên. Sao 1 đi trên một đường tròn bán kính $a_1$ với tốc độ $2\pi a_1/P$. Chỉ phần vận tốc của nó dọc theo đường ngắm làm dịch các vạch của nó. Phần ấy dao động giữa $+K_1$ và $-K_1$ quanh vận tốc của khối tâm, với
$$ K_1 = \frac{2 \pi a_1 \sin i}{P} , \qquad K_2 = \frac{2 \pi a_2 \sin i}{P} . $$
Các biên độ $K_1$ và $K_2$ được đọc từ hai đường cong. Tỉ số của chúng cho tỉ số khối lượng theo @eq:hrd-orbit-ratio, với $\sin i$ và $P$ triệt tiêu:
$$ \frac{m_1}{m_2} = \frac{K_2}{K_1} . $$ {#eq:hrd-mass-ratio}
Tổng của chúng cho $a \sin i = a_1 \sin i + a_2 \sin i = (K_1 + K_2) P/(2\pi)$. Thay $a$ vào @eq:kepler-third-law, $m_1 + m_2 = 4\pi^2 a^3/(G P^2)$, rồi nhân cả hai vế với $\sin^3 i$:
$$ (m_1 + m_2) \sin^3 i = \frac{P\,(K_1 + K_2)^3}{2 \pi G} . $$ {#eq:hrd-sb-mass}
:::

@fig:hrd-velocity-curves cho thấy các đường cong vận tốc của một sao đôi có quỹ đạo tròn và quang phổ ở bốn thời điểm. Khi một sao tiến về phía ta, sao kia lùi ra xa, nên hai đường cong dao động ngược chiều nhau. Mỗi vạch tách làm hai ở các tốc độ lớn nhất, và hai nửa nhập lại khi cả hai sao cắt ngang đường ngắm. Sao có biên độ nhỏ hơn là sao nặng hơn, như @eq:hrd-mass-ratio cho biết. Chương 5 đã cân một cặp như thế trong @exr:spc-binary.

::: figure fig:hrd-velocity-curves {fig=a1-08-velocity-curves width=1 interactive=hrd-binary}
Một sao đôi quang phổ có quỹ đạo tròn nhìn từ cạnh bên, với các số của @ex:hrd-sb-masses. Trên: vận tốc xuyên tâm của sao 1 (nét liền) và sao 2 (nét đứt) theo thời gian, trong hai chu kì. Vận tốc của khối tâm được lấy bằng 0. Dưới: vạch H$\alpha$ trong ánh sáng của cặp sao ở bốn thời điểm a, b, c và d. Ở a và c vạch tách làm hai. Ở b và d hai sao chuyển động ngang qua đường ngắm, và hai vạch nhập lại. Trong hình động, các thanh trượt đặt tỉ số khối lượng và góc nghiêng, còn các quỹ đạo, các đường cong vận tốc và đường cong ánh sáng thay đổi theo.
:::

Các độ dịch chỉ cho tốc độ nhân với $\sin i$, nên @eq:hrd-sb-mass cho khối lượng nhân với $\sin^3 i$. Đó là các cận dưới: một quỹ đạo nhìn ở $i = \qty{30}{°}$ giấu đi bảy phần tám khối lượng. Tỉ số của @eq:hrd-mass-ratio không cần độ nghiêng. Vậy làm sao có được chính các khối lượng? Ta cần $i$, và một lần che khuất cho ta biết nó.

::: example ex:hrd-sb-masses (Một cặp sao được cân bằng các vạch của nó)
Một sao đôi quang phổ có chu kì $P = \qty{5.00}{d}$, và các đường cong vận tốc của nó có biên độ $K_1 = \qty{81.0}{km/s}$ và $K_2 = \qty{108.0}{km/s}$. Quỹ đạo của nó được nhìn từ cạnh bên, $i = \qty{90}{°}$. Hãy tìm khối lượng của hai ngôi sao và khoảng cách giữa chúng.

Trong đơn vị SI, $P = \qty{4.320e5}{s}$ và $K_1 + K_2 = \qty{1.890e5}{m/s}$. Theo @eq:hrd-sb-mass với $\sin i = 1$,
$$ m_1 + m_2 = \frac{\qty{4.320e5}{s} \times (\qty{1.890e5}{m/s})^3}{2\pi \times \const{G}} = \qty{6.955e30}{kg} . $$
Với $M_\odot = \qty{1.989e30}{kg}$, giá trị này là $3{,}50\,M_\odot$. Theo @eq:hrd-mass-ratio, $m_1/m_2 = 108{,}0/81{,}0 = 1{,}333$, nên sao 1 chiếm $108{,}0/189{,}0$ của tổng: $m_1 = 2{,}00\,M_\odot$ và $m_2 = 1{,}50\,M_\odot$. Khoảng cách giữa hai ngôi sao là
$$ a = \frac{(K_1 + K_2) P}{2\pi} = \frac{\qty{1.890e5}{m/s} \times \qty{4.320e5}{s}}{2\pi} = \qty{1.299e10}{m} , $$
tức $18{,}7\,R_\odot$, khoảng một phần năm khoảng cách từ Sao Thủy đến Mặt Trời.
:::

## Sao đôi che khuất

Nếu ta nhìn quỹ đạo gần như từ cạnh bên, mỗi sao đi qua phía trước sao kia một lần trong mỗi chu kì, và ánh sáng của cặp sao giảm xuống. Một **sao đôi che khuất** là một sao đôi có hai sao đi qua phía trước nhau khi nhìn từ Trái Đất. Ánh sáng của nó mờ đi vào những thời điểm đều đặn. Đồ thị của ánh sáng theo thời gian là đường cong ánh sáng của nó. @fig:hrd-light-curve cho thấy một đường cong như vậy, cùng hình học ở mỗi lần giảm sáng.

::: figure fig:hrd-light-curve {fig=a1-08-light-curve width=1}
Ánh sáng của sao đôi trong @ex:hrd-sb-masses và @ex:hrd-eclipse-radii, với quỹ đạo nhìn từ cạnh bên và bỏ qua sự tối ở rìa đĩa. (a) Ánh sáng theo thời gian trong một chu kì, tính theo phần của ánh sáng bên ngoài các lần giảm sáng. Bên cạnh mỗi lần giảm sáng là hai đĩa sao như ta thấy ở giữa lần ấy. Trong lần giảm sâu, sao lạnh hơn đi qua phía trước sao nóng hơn, còn trong lần giảm nông nó đi ra phía sau. (b) Lần giảm sâu trên một thang thời gian lớn hơn, với bốn lần tiếp xúc từ 1 đến 4 và hai đĩa sao ở mỗi lần.
:::

Hai lần giảm sáng có độ sâu khác nhau. Vì sao một lần lại che nhiều ánh sáng hơn lần kia? Ở giữa mỗi lần giảm sáng trong @fig:hrd-light-curve, sao nhỏ hơn che một diện tích đĩa bằng diện tích của chính nó. Trong lần giảm sâu, diện tích ấy bị lấy từ sao nóng hơn, còn trong lần giảm nông thì từ sao lạnh hơn. Mỗi mét vuông của một sao nóng hơn phát ra nhiều ánh sáng hơn, theo @eq:str-luminosity-radius, nên lần giảm sâu hơn che sao nóng hơn. Tỉ số độ sâu cho tỉ số nhiệt độ của hai bề mặt.

Thời gian cho kích thước. Lần che khuất bắt đầu ở lần tiếp xúc thứ nhất, khi mép hai đĩa chạm nhau. Ở lần tiếp xúc thứ hai, đĩa nhỏ nằm trọn phía trước đĩa lớn, và ở lần thứ ba nó bắt đầu rời đi. Ở lần tiếp xúc thứ tư, lần che khuất kết thúc. Xét một quỹ đạo được nhìn đúng từ cạnh bên, để đĩa nhỏ đi qua chính giữa đĩa lớn. Trong khoảng thời gian ngắn của một lần che khuất, hai sao đi gần như theo đường thẳng, với tốc độ $v = K_1 + K_2$ của sao này so với sao kia. Từ lần tiếp xúc thứ nhất đến thứ tư, sao nhỏ đi qua một quãng $2(R_\mathrm{L} + R_\mathrm{S})$, và từ lần thứ hai đến thứ ba một quãng $2(R_\mathrm{L} - R_\mathrm{S})$. Ở đây $R_\mathrm{L}$ và $R_\mathrm{S}$ là bán kính của sao lớn hơn và sao nhỏ hơn. Cộng và trừ hai khoảng thời gian:
$$ R_\mathrm{L} = \frac{v}{4} \left( t_{14} + t_{23} \right) , \qquad R_\mathrm{S} = \frac{v}{4} \left( t_{14} - t_{23} \right) , $$ {#eq:hrd-eclipse-radii}
với $t_{14}$ là thời gian từ lần tiếp xúc thứ nhất đến thứ tư và $t_{23}$ từ lần thứ hai đến thứ ba.

::: example ex:hrd-eclipse-radii (Hai bán kính từ độ dài của một lần giảm sáng)
Sao đôi của @ex:hrd-sb-masses có che khuất. Mỗi lần giảm sáng kéo dài $t_{14} = \qty{6.54}{h}$ từ lần tiếp xúc thứ nhất đến thứ tư, và đáy phẳng của nó kéo dài $t_{23} = \qty{0.82}{h}$. Hãy tìm bán kính của hai ngôi sao.

Hai sao chuyển động so với nhau với $v = \qty{81.0}{km/s} + \qty{108.0}{km/s} = \qty{189.0}{km/s}$. Tổng hai khoảng thời gian là $\qty{7.36}{h} = \qty{26500}{s}$ và hiệu của chúng là $\qty{5.72}{h} = \qty{20590}{s}$. Theo @eq:hrd-eclipse-radii,
$$ R_\mathrm{L} = \frac{\qty{1.890e5}{m/s} \times \qty{26500}{s}}{4} = \qty{1.252e9}{m} , \qquad R_\mathrm{S} = \frac{\qty{1.890e5}{m/s} \times \qty{20590}{s}}{4} = \qty{9.73e8}{m} . $$
Với $R_\odot = \const{R_sun}$, hai bán kính là $1{,}80\,R_\odot$ và $1{,}40\,R_\odot$. Các đường cong vận tốc cho biết sao nào ở phía trước trong mỗi lần giảm sáng, và ở đây sao $2{,}00\,M_\odot$ là sao lớn hơn.
:::

Một lần che khuất cũng xác định độ nghiêng. Hai sao của @ex:hrd-eclipse-radii cách nhau $18{,}7\,R_\odot$, và tổng bán kính của chúng là $3{,}2\,R_\odot$. Chúng chỉ che được nhau nếu quỹ đạo nghiêng khỏi phương nhìn từ cạnh bên một góc nhỏ hơn góc có sin bằng $3{,}2/18{,}7$, khoảng $\qty{10}{°}$. Vậy $i$ lớn hơn $\qty{80}{°}$, và $\sin^3 i$ lớn hơn 0,95. Hình dạng của các lần giảm sáng xác định $i$ chặt hơn nữa, và các khối lượng của @eq:hrd-sb-mass trở thành khối lượng thật, không còn là cận dưới.

## Khối lượng và bán kính của các ngôi sao

Một sao đôi vừa che khuất vừa cho thấy vạch của cả hai sao cho ta mọi thứ cùng lúc. Các đường cong vận tốc cho $K_1$, $K_2$ và $P$, còn đường cong ánh sáng cho $i$ và độ dài của các lần giảm sáng. Từ đó ra hai khối lượng và hai bán kính, tính bằng kilôgam và mét. Với nhiệt độ lấy từ quang phổ, $L = 4\pi R^2 \sigma T_\mathrm{eff}^4$ khi đó cho độ trưng, mà không cần đến khoảng cách.

Torres, Andersen và Giménez đã tập hợp các sao đôi loại này có khối lượng và bán kính được biết với sai số 3 phần trăm hoặc nhỏ hơn [@torres2010]. Họ chọn các cặp tách rời, có hai sao cách xa nhau so với bán kính của chúng và không trao đổi vật chất. Mỗi sao trong một cặp như thế sống như một sao đơn. Danh sách có 95 sao đôi và 190 ngôi sao, từ $0{,}21\,M_\odot$ đến $27\,M_\odot$, là bộ dữ liệu `eclipsing-binaries`. Sai số trung vị là 1,0 phần trăm cho khối lượng và 1,1 phần trăm cho bán kính.

@fig:hrd-mass-radius cho thấy kết quả. Phần lớn các ngôi sao nằm trong một dải hẹp, và Mặt Trời nằm trong dải ấy. Khớp một đường thẳng qua các lôgarit cho $R \propto M^{0{,}67}$ với các sao dãy chính này. Bán kính của chúng đi từ $0{,}24\,R_\odot$ cho sao nhẹ nhất, CM Draconis B, đến $8{,}1\,R_\odot$ cho sao nặng nhất, V3903 Sagittarii A. Vài sao nằm trên dải lớn hơn nhiều so với các sao khác cùng khối lượng. Hai sao khổng lồ của OGLE 051019 có khoảng $3\,M_\odot$ và 20 đến $26\,R_\odot$. Những sao này đang rời dãy chính, và Chương 9 sẽ theo dõi chúng. Mục sau chuyển từ bán kính sang độ trưng của cùng các ngôi sao ấy.

::: figure fig:hrd-mass-radius {fig=a1-08-mass-radius width=0.8}
Bán kính theo khối lượng, cả hai trên thang lôgarit, cho 190 ngôi sao trong các sao đôi che khuất tách rời của Torres và cộng sự [@torres2010]. Mỗi sao có thanh sai số của nó, với phần lớn các sao thì nhỏ hơn chấm. Chấm đặc: các sao thuộc dãy chính. Vòng tròn rỗng: các sao khổng lồ và các sao vẫn đang co lại về phía dãy chính. Dấu chữ thập là Mặt Trời.
:::

::: check chk:hrd-binary-masses
1. Hai sao của một sao đôi đi trên các elip quanh khối tâm của chúng, elip này lớn gấp 3 lần elip kia. Tỉ số khối lượng của chúng là bao nhiêu? Sao nào nặng hơn?
2. Một sao đôi thị giác có $a = \qty{4}{au}$ và $P = \qty{4}{yr}$. Hãy tìm tổng khối lượng theo khối lượng Mặt Trời.
3. Các đường cong vận tốc của một sao đôi có $K_1 = \qty{30}{km/s}$ và $K_2 = \qty{60}{km/s}$. Sao nào nặng hơn, và nặng hơn bao nhiêu lần? Vì sao câu trả lời không phụ thuộc vào $i$?
4. Trong một sao đôi che khuất, lần giảm sáng sâu xảy ra khi sao X bị che. Sao nào nóng hơn?
:::
