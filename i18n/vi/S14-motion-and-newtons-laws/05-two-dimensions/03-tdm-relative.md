---
title: Vận tốc tương đối
source: content/S14-motion-and-newtons-laws/05-two-dimensions/03-tdm-relative.md
source_hash: "4ab1bc38"
translator: agent
reviewed_by: ""
---

Ở @sec:vel-relative, một người đi bộ đi dọc một đoàn tàu, và hai vận tốc trên một đường thẳng được cộng như các con số. Trong một mặt phẳng, cùng quy tắc đó cộng chúng như các vectơ.

## Quy tắc

Mỗi vận tốc đều do một người quan sát đo, và nó là vận tốc so với người quan sát đó: một **vận tốc tương đối**. Một chiếc thuyền chuyển động trên một dòng sông. Vận tốc của nó so với nước là $\mathbf{v}_\text{BR}$, với B là thuyền (boat) và R là dòng sông (river). Nước chuyển động so với mặt đất với $\mathbf{v}_\text{RG}$, với G là mặt đất (ground). Vận tốc của thuyền so với mặt đất là tổng vectơ
$$ \mathbf{v}_\text{BG} = \mathbf{v}_\text{BR} + \mathbf{v}_\text{RG} . $$ {#eq:tdm-rel-sum}
Hãy đọc các chữ cái như một chuỗi: thuyền so với sông, sông so với mặt đất, vậy thuyền so với mặt đất. Hai chữ cái ở giữa giống nhau. Quy tắc này đúng khi mọi tốc độ đều nhỏ hơn rất nhiều so với tốc độ ánh sáng, như ở @sec:vel-relative.

## Một chiếc thuyền qua sông

::: example ex:tdm-boat (Một chiếc thuyền qua sông)
Một dòng sông rộng \qty{60}{m} (số liệu giả định). Một chiếc thuyền chuyển động với \qty{3.0}{m/s} so với nước và hướng mũi thẳng sang bờ bên kia. Dòng nước chảy với \qty{2.0}{m/s} dọc theo sông. Thuyền cần bao lâu để qua sông? Nó cập bờ ở cách bao xa về phía hạ lưu? Tốc độ của nó so với mặt đất là bao nhiêu?

Các trục: cho $x$ hướng dọc theo sông, theo chiều dòng nước, và $y$ hướng thẳng sang bờ bên kia, @fig:tdm-boat. Khi đó $\mathbf{v}_\text{BR}$ có các thành phần 0 và \qty{3.0}{m/s}, và $\mathbf{v}_\text{RG}$ có các thành phần \qty{2.0}{m/s} và 0. Cộng các thành phần: $\mathbf{v}_\text{BG}$ có $v_x = \qty{2.0}{m/s}$ và $v_y = \qty{3.0}{m/s}$.

Thời gian: chỉ có $v_y$ đưa thuyền sang bờ bên kia, nên $t = \qty{60}{m} / \qty{3.0}{m/s} = \qty{20}{s}$.

Độ trôi: trong thời gian này, dòng nước đưa thuyền đi $\qty{2.0}{m/s} \times \qty{20}{s} = \qty{40}{m}$ về phía hạ lưu.

Tốc độ: các thành phần vuông góc với nhau, nên @eq:tdm-pythagoras cho $v_\text{BG} = \sqrt{2{,}0^2 + 3{,}0^2} = \sqrt{13} = \qty{3.61}{m/s}$. Hướng của nó là sang bờ bên kia 3 ứng với dọc theo sông 2.

Kiểm tra: trong \qty{20}{s} với $\sqrt{13}$ m/s, thuyền đi được \qty{72.1}{m}. Đường thẳng từ điểm xuất phát tới điểm cập bờ cũng dài $\sqrt{60^2 + 40^2} = \qty{72.1}{m}$.
:::

::: figure fig:tdm-boat {fig=s14-05-boat width=1 interactive=tdm-river}
(a) Một dòng sông rộng \qty{60}{m} nhìn từ trên xuống, với dòng nước \qty{2.0}{m/s}. Thuyền hướng mũi thẳng sang bờ bên kia và cập bờ cách \qty{40}{m} về phía hạ lưu. (b) Các vận tốc: $\mathbf{v}_\text{BR}$ \qty{3.0}{m/s} sang bờ bên kia cộng với $\mathbf{v}_\text{RG}$ \qty{2.0}{m/s} dọc theo sông cho $\mathbf{v}_\text{BG}$ \qty{3.61}{m/s}.
:::

Dòng nước không làm thay đổi thời gian qua sông. Một dòng nước nhanh hơn đưa thuyền đi xa hơn về phía hạ lưu, nhưng việc qua sông vẫn mất \qty{20}{s}, vì dòng nước không có thành phần nào hướng sang bờ bên kia. Để cập bờ ở điểm đối diện thẳng với điểm xuất phát, thuyền phải hướng mũi hơi ngược lên phía thượng lưu. Khi đó một thành phần vận tốc của nó chống lại dòng nước, và việc qua sông mất nhiều thời gian hơn.

## Một chiếc máy bay trong gió ngang

::: example ex:tdm-plane (Một chiếc máy bay trong gió ngang)
Một chiếc máy bay bay với \qty{250}{km/h} so với không khí và hướng mũi về phía bắc. Gió thổi về phía đông với \qty{60}{km/h} (số liệu giả định). Tìm vận tốc của máy bay so với mặt đất. Phi công phải hướng mũi máy bay theo hướng nào để bay thẳng về phía bắc?

Quy tắc: với P là máy bay (plane) và A là không khí (air), $\mathbf{v}_\text{PG} = \mathbf{v}_\text{PA} + \mathbf{v}_\text{AG}$.

Tổng: với $x$ hướng về phía đông và $y$ hướng về phía bắc, các thành phần của $\mathbf{v}_\text{PG}$ là $v_x = \qty{60}{km/h}$ và $v_y = \qty{250}{km/h}$. Chúng vuông góc với nhau, nên $v_\text{PG} = \sqrt{60^2 + 250^2} = \sqrt{66\,100} = \qty{257}{km/h}$. Hướng là 60 về phía đông ứng với 250 về phía bắc, hơi lệch về phía đông so với hướng bắc, @fig:tdm-plane.

Thẳng về phía bắc: tổng không được có thành phần hướng đông. Vì vậy phi công hướng mũi máy bay hơi lệch về phía tây, cho tới khi thành phần hướng tây của $\mathbf{v}_\text{PA}$ bằng \qty{60}{km/h} và triệt tiêu gió. Độ lớn của $\mathbf{v}_\text{PA}$ vẫn là \qty{250}{km/h}, và bây giờ nó là cạnh dài của tam giác. Vậy thành phần hướng bắc của nó là $\sqrt{250^2 - 60^2} = \qty{243}{km/h}$, và đây là tốc độ so với mặt đất.

Kiểm tra: máy bay đi về phía bắc chậm hơn tốc độ của nó trong không khí, vì một thành phần vận tốc của nó triệt tiêu gió.
:::

::: figure fig:tdm-plane {fig=s14-05-plane width=0.9}
(a) Máy bay hướng mũi về phía bắc với \qty{250}{km/h} so với không khí. Với gió \qty{60}{km/h} thổi về phía đông, nó chuyển động với \qty{257}{km/h} so với mặt đất, hơi lệch về phía đông so với hướng bắc. (b) Khi hướng mũi hơi lệch về phía tây, máy bay bay thẳng về phía bắc với \qty{243}{km/h}.
:::

## Mưa rơi trên một chiếc ô tô

Mưa rơi thẳng đứng xuống với \qty{6.0}{m/s} vào một ngày không có gió (số liệu giả định). Một chiếc ô tô chạy qua cơn mưa với \qty{15}{m/s}. Với D là một giọt mưa (drop) và C là ô tô (car), @eq:tdm-rel-sum cho $\mathbf{v}_\text{DG} = \mathbf{v}_\text{DC} + \mathbf{v}_\text{CG}$. Vậy vận tốc của một giọt mưa so với ô tô là một hiệu:
$$ \mathbf{v}_\text{DC} = \mathbf{v}_\text{DG} - \mathbf{v}_\text{CG} = \mathbf{v}_\text{DG} + (-\mathbf{v}_\text{CG}) . $$ {#eq:tdm-rain}
So với ô tô, các giọt mưa chuyển động lùi về phía sau \qty{15}{m/s} và đi xuống \qty{6.0}{m/s}, @fig:tdm-rain. Độ lớn là $\sqrt{15^2 + 6{,}0^2} = \qty{16.2}{m/s}$. Các vệt mưa trên cửa kính bên nghiêng theo tỉ số xuống 6 ứng với lùi 15. Một chiếc ô tô nhanh hơn cho các vệt mưa thoải hơn, và một chiếc ô tô đứng yên cho các vệt mưa thẳng đứng xuống.

::: figure fig:tdm-rain {fig=s14-05-rain width=0.9}
(a) Nhìn từ mặt đất, mưa rơi thẳng đứng xuống với \qty{6.0}{m/s} và ô tô chuyển động với \qty{15}{m/s}. (b) Nhìn từ ô tô, các giọt mưa chuyển động lùi về phía sau và đi xuống với \qty{16.2}{m/s}, xuống 6 ứng với lùi 15.
:::

Mỗi vận tốc là vận tốc so với một cái gì đó. Trong mỗi bài toán, trước hết hãy gọi tên người quan sát, rồi viết chuỗi các chữ cái.

::: check chk:tdm-relative
1. Một người bơi với \qty{1.2}{m/s} so với nước, thẳng sang bờ bên kia của một dòng sông có dòng nước \qty{0.5}{m/s}. Tìm tốc độ của người bơi so với mặt đất.
2. Ở @ex:tdm-boat, dòng nước chảy với \qty{4.0}{m/s} thay vì \qty{2.0}{m/s}. Tìm thời gian qua sông, độ trôi và tốc độ so với mặt đất.
3. Một chiếc máy bay hướng mũi về phía đông với \qty{300}{km/h} so với không khí. Gió thổi về phía tây với \qty{50}{km/h}. Tìm vận tốc của máy bay so với mặt đất.
4. Trong ví dụ mưa rơi trên ô tô, vận tốc của ô tô so với một giọt mưa là bao nhiêu?
:::
