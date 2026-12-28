---
title: Tán xạ nhìn từ phòng thí nghiệm
source: content/M3-analytical-mechanics/05-central-forces-and-scattering/08-orb-lab-frame.md
source_hash: "b8fc3225"
translator: agent:m1ch12
reviewed_by: ""
---

Mọi góc và năng lượng trong nửa này của chương đều thuộc về chuyển động tương đối, tức chuyển động của vật có khối lượng rút gọn. Một máy đếm trong phòng thí nghiệm thấy một điều khác: bia ban đầu đứng yên, và cả hai vật đều chuyển động sau va chạm. Mục này chuyển các góc và năng lượng của chuyển động tương đối thành các góc và năng lượng trong hệ phòng thí nghiệm. Nó cũng cho thấy vì sao Geiger và Marsden dùng vàng chứ không dùng hiđrô.

## Hai hệ quy chiếu

Một hạt của chùm, khối lượng $m_1$ và tốc độ $v$, đập vào một bia khối lượng $m_2$ đang đứng yên. Trong hệ phòng thí nghiệm, động năng của nó là $K = \tfrac12 m_1v^2$. Vận tốc tương đối ở xa cũng là $v$, vì bia đứng yên, nên năng lượng của chuyển động tương đối là

$$ E = \tfrac12\mu v^2 = \frac{m_2}{m_1 + m_2}\,K . $$ {#eq:orb-cm-energy}

Phần còn lại của $K$ là động năng của khối tâm, và không lực nào giữa hai vật có thể thay đổi nó. Trong hệ quy chiếu khối tâm, hạt của chùm chuyển động với tốc độ $(m_2/M)\,v$ trước và sau va chạm, và hướng của nó quay một góc $\Theta$. Khối tâm chuyển động với tốc độ $(m_1/M)\,v$ dọc theo chùm. Cộng hai vận tốc đó cho góc $\theta_1$ của hạt của chùm trong hệ phòng thí nghiệm, như M1 đã tìm ra (@eq:lab-scattering-angle):

$$ \tan\theta_1 = \frac{\sin\Theta}{\cos\Theta + m_1/m_2} . $$ {#eq:orb-lab-angle}

Bia bay đi theo góc $\theta_2 = (180^\circ - \Theta)/2$ so với chùm, ở phía bên kia. Nó lấy đi phần

$$ \frac{K_2}{K} = \frac{4m_1m_2}{(m_1 + m_2)^2}\sin^2\frac{\Theta}{2} $$ {#eq:orb-recoil}

của năng lượng, nên hạt của chùm bay đi với năng lượng nhỏ hơn lúc tới (@exr:orb-recoil).

::: figure fig:orb-lab-angles {fig=m3-05-lab-angles width=0.65}
Góc $\theta_1$ của hạt của chùm trong hệ phòng thí nghiệm theo góc $\Theta$ của chuyển động tương đối, từ @eq:orb-lab-angle. Với hạt alpha tới vàng, $m_1/m_2 = 0{,}020$, hai góc khác nhau nhiều nhất $1{,}2^\circ$. Với hai khối lượng bằng nhau, $\theta_1 = \Theta/2$. Với hạt alpha tới hiđrô, $m_1/m_2 = 3{,}97$, $\theta_1$ không bao giờ vượt quá $14{,}6^\circ$.
:::

## Vàng

Với hạt alpha tới vàng, $m_1/m_2 = 4{,}0026/196{,}97 = 0{,}0203$. Khi đó @eq:orb-cm-energy cho $E = 0{,}980\,K$. Hạt alpha bị lệch $\Theta = 150^\circ$ trong hệ quy chiếu khối tâm sẽ bay đi theo góc $\theta_1 = 149{,}4^\circ$ trong hệ phòng thí nghiệm. Ở $90^\circ$, góc trong hệ phòng thí nghiệm là $88{,}8^\circ$. Hạt nhân vàng giật lùi với nhiều nhất $4m_1m_2/M^2 = 7{,}8$ phần trăm năng lượng, khi hạt alpha bị bật thẳng trở lại. Vậy với một bia nặng, hệ phòng thí nghiệm và hệ quy chiếu khối tâm khác nhau vài phần trăm. Độ thay đổi hai phần trăm của $d$ trong @ex:orb-closest có cỡ này. Tốt hơn nữa, các thay đổi triệt tiêu nhau ở bậc nhất theo $m_1/m_2$. Trong hệ phòng thí nghiệm, số đếm tuân theo @eq:orb-rutherford tại góc trong hệ phòng thí nghiệm, với $d = k/K$ của một hạt nhân cố định. Với vàng, kết quả chính xác đến 0,1 phần trăm (@exr:orb-lab-cross-section).

## Vì sao không dùng hiđrô

Hiđrô có vẻ là bia đơn giản nhất: một proton và một electron. Với hạt alpha tới proton, $m_1/m_2 = 4{,}0026/1{,}0078 = 3{,}97$. Lúc này khối tâm chuyển động nhanh hơn hạt alpha chuyển động trong hệ quy chiếu khối tâm. Dù hạt alpha quay thế nào trong hệ đó, nó vẫn bị mang về phía trước. Theo M1 (@eq:max-scattering-angle), góc của nó trong hệ phòng thí nghiệm không bao giờ vượt quá

$$ \sin\theta_\mathrm{max} = \frac{m_2}{m_1} = 0.252 , \qquad \theta_\mathrm{max} = 14.6^\circ . $$

Một hạt alpha không thể bật trở lại từ hiđrô, dù lực giữa chúng là gì. Một chớp sáng ở $150^\circ$ từ một lá hiđrô là điều không thể, nên các số đếm ở góc lớn không nói gì về lực tác dụng lên hiđrô. Proton nhận tới $4m_1m_2/M^2 = 64$ phần trăm năng lượng và bay về phía trước. Vàng có những ưu điểm ngược lại. Khối lượng của nó giữ hệ phòng thí nghiệm gần với hệ quy chiếu khối tâm. Điện tích của nó làm $d$ lớn, và cùng với $d$ là tiết diện tán xạ. Ở cùng năng lượng, tiết diện tán xạ Rutherford của vàng bằng $79^2 = 6241$ lần tiết diện tán xạ của một điện tích cố định $e$.

::: check chk:orb-lab-frame
1. Một hạt alpha \qty{7.7}{MeV} đập vào vàng. Bao nhiêu năng lượng nằm trong chuyển động tương đối, và bao nhiêu ở lại với khối tâm?
2. Dùng @eq:orb-lab-angle để chứng tỏ rằng $\theta_1 = \Theta/2$ khi hai khối lượng bằng nhau.
3. Một proton đập vào một đơteron đứng yên. Góc lớn nhất mà proton có thể bị lệch trong hệ phòng thí nghiệm là bao nhiêu? Còn một đơteron đập vào một proton thì sao?
:::
