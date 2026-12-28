---
title: Cân bằng và môn nhảy cao
source: content/S15-energy-momentum-and-rotation/08-centre-of-mass-motion/03-cmo-balance.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Hãy đứng áp gót chân và lưng vào tường, rồi thử nhặt đồng xu trên sàn ngay trước mũi chân. Bạn sẽ chúi về phía trước, hoặc đành bỏ cuộc. Khi đứng xa tường, động tác này lại rất dễ. Sự khác biệt nằm ở một điểm trên cơ thể bạn và phần sàn dưới hai bàn chân.

## Trọng tâm

Mỗi phần của vật đều có trọng lượng, và các trọng lượng này cộng lại thành trọng lượng $M g$ của cả vật. Chúng tác dụng như một lực duy nhất đặt tại một điểm, gọi là **trọng tâm**: điểm đặt của trọng lượng. Trong trường hấp dẫn đều, mọi phần có cùng $g$, nên trọng lượng của mỗi phần bằng khối lượng của phần đó nhân với $g$. Khi đó, xét trung bình có trọng số với các trọng số $m_1 g$, $m_2 g$, và cứ thế. Trung bình này cũng chính là trung bình có trọng số với các khối lượng, @eq:cmo-line. Vậy trong trường hấp dẫn đều, trọng tâm trùng với khối tâm. Trên Trái Đất, $g$ hầu như không đổi trong phạm vi một người hay một ngôi nhà. Vậy với những vật như vậy, hai điểm này trùng nhau.

Dây dọi, tức vật nặng nhỏ buộc vào sợi dây, cho biết đường thẳng đứng đi qua một điểm. Treo một vật vào đinh ghim rồi chờ vật đứng yên. Trọng tâm của vật sẽ dừng lại ngay dưới đinh ghim. Cây búa cân bằng trên ngón tay cũng theo cách đó, với trọng tâm nằm ngay phía trên ngón tay.

## Cân bằng trên mặt chân đế

Mặt chân đế của một vật là phần sàn nằm trong đường bao quanh các phần chạm sàn của vật. Với một người, đó là hai bàn chân và phần sàn giữa chúng. Vật đứng yên trên mặt chân đế sẽ không đổ khi đường thẳng đứng qua trọng tâm đi qua mặt chân đế [@urone2022, Section 9.3]. Khi đó, nếu vật hơi nghiêng, trọng lượng và lực đẩy của sàn làm vật quay trở lại. Khi đường thẳng đó đi ra ngoài mặt chân đế, cũng hai lực ấy làm vật quay tiếp, và vật đổ, @fig:cmo-lean. Chương 9 của tập này đo tác dụng làm quay đó, gọi là mômen lực. Ở đây chỉ cần quy tắc về đường thẳng đứng.

::: figure fig:cmo-lean {fig=s15-08-lean width=1}
Người nghiêng về phía trước như một khối cứng, vẽ cùng tỉ lệ, với trọng lượng đặt tại trọng tâm. Hãy nhìn chỗ đường nét đứt từ trọng tâm gặp sàn: (a) và (b) bên trong mặt chân đế, (c) phía trước mũi chân.
:::

Quay lại với bức tường. Khi bạn cúi về phía trước, hông bạn lùi ra sau, nên trọng tâm vẫn ở phía trên hai bàn chân. Bức tường chặn hông lại, nên đường thẳng đứng dời ra phía trước mũi chân, và bạn chúi về phía trước. Mặt chân đế rộng và trọng tâm thấp làm vật khó bị lật. Khi đó đường thẳng đứng phải dời xa hơn mới ra khỏi mặt chân đế.

::: example ex:cmo-box (Chiếc tủ bị lật)
Chiếc tủ đồng chất rộng \qty{0.40}{m} và cao \qty{1.20}{m}. Bạn nghiêng tủ quanh một cạnh đáy rồi buông tay, @fig:cmo-box. Tìm góc nghiêng mà khi vượt quá thì tủ lật đổ thay vì đổ trở lại.

Dữ kiện: $w = \qty{0.40}{m}$; $h = \qty{1.20}{m}$.

Ước lượng: tủ cao gấp ba lần bề rộng, nên tủ lật ở góc nhỏ, nhỏ hơn hẳn \qty{45}{°}.

*Trọng tâm.* Tủ đồng chất, nên theo tính đối xứng, trọng tâm nằm ở chính giữa tủ, @sec:cmo-finding. Trọng tâm cách cạnh bên $w/2$ và cách đáy $h/2$.

*Điểm sắp lật.* Đường thẳng đứng qua trọng tâm đi qua cạnh đáy khi đoạn nối cạnh đáy với trọng tâm thẳng đứng. Đoạn đó hợp với cạnh bên của tủ góc $\theta$, nên tủ phải nghiêng đúng góc này:
$$ \tan\theta = \frac{w/2}{h/2} = \frac{w}{h} = 0.333 , $$
và phím $\tan^{-1}$ cho $\theta = \qty{18.43}{°}$, khoảng \qty{18}{°}. Nghiêng ít hơn góc này, tủ đổ trở lại. Nghiêng quá góc này, tủ lật đổ.

Đơn vị: $\mathrm{m} \div \mathrm{m}$ không có đơn vị, đúng như tang của một góc.

Kiểm tra: khối lập phương, với $w = h$, cho $\tan\theta = 1$ và \qty{45}{°}. Tấm phẳng dẹt, với $h$ nhỏ hơn nhiều so với $w$, phải nghiêng gần \qty{90}{°}. Đồ nặng trong ngăn kéo dưới cùng làm trọng tâm thấp xuống và làm $\theta$ tăng lên.
:::

::: figure fig:cmo-box {fig=s15-08-box width=0.9}
Chiếc tủ của @ex:cmo-box ở ba góc nghiêng quanh cạnh đáy bên phải, vẽ cùng tỉ lệ. Hãy nhìn đường nét đứt từ tâm: (a) gặp sàn phía trong cạnh đáy, (b) đi qua cạnh đáy ở góc $\theta$, (c) gặp sàn phía ngoài cạnh đáy.
:::

## Kiểu nhảy Fosbury

Khi vận động viên nhảy cao rời mặt đất, parabol của khối tâm đã được định sẵn, như ở @sec:cmo-motion. Vì vậy cú nhảy có hai nhiệm vụ [@dapena2002]. Cú giậm nhảy phải đưa khối tâm lên cao nhất có thể. Sau đó cơ thể phải chuyển động trên không để vượt qua xà đặt càng sát đỉnh parabol càng tốt. Với cùng một độ cao đỉnh, hạ thấp một số phần cơ thể giúp các phần khác lên cao hơn. Mỗi kĩ thuật mới kể từ cuối thế kỉ 18 lại tận dụng ý tưởng này tốt hơn một chút.

Làm sao cơ thể vượt qua được thanh xà mà khối tâm không lên tới? Trong kiểu nhảy Fosbury (lưng qua xà), vận động viên nằm ngửa khi qua xà, cơ thể nằm ngang và vuông góc với xà. Dick Fosbury đã vô địch Thế vận hội 1968 tại Mexico City bằng kiểu nhảy này. Lưng uốn cong qua xà. Hông đi qua phía trên xà, còn đầu, tay và chân buông thấp hơn xà ở cả hai bên. Khi đó khối tâm nằm dưới hông và sát xà. Trong mô hình ở @fig:cmo-flop, khối tâm đi qua hơi thấp hơn xà. Theo Dapena, khi qua xà, kiểu nhảy Fosbury lợi hơn kiểu úp bụng (dive straddle) cũ khoảng \qty{5}{cm} đến \qty{7}{cm}. Bù lại, kiểu Fosbury mất khoảng chừng ấy ở độ cao của cú giậm nhảy. Dù vậy, đến năm 2002 mọi vận động viên nhảy cao đều dùng nó. Kiểu này dễ học hơn nhiều [@dapena2002].

::: figure fig:cmo-flop {fig=s15-08-flop width=0.6}
Mô hình kiểu nhảy Fosbury, nhìn dọc theo xà, với tỉ lệ khối lượng làm tròn cho các phần cơ thể. Đây là mô hình, không phải cú nhảy đo được. Hãy nhìn khối tâm, nằm dưới đường nét đứt ở độ cao của xà, trong lúc cơ thể uốn cong đi qua phía trên xà.
:::

::: check chk:cmo-balance
1. Trọng tâm của một người trên Trái Đất có trùng với khối tâm của người đó không? Hãy giải thích.
2. Chiếc hộp đồng chất rộng \qty{0.50}{m} và cao \qty{1.00}{m}. Tìm góc nghiêng quanh một cạnh đáy mà tại đó hộp bắt đầu lật đổ.
3. Vì sao người đứng dang hai chân khó bị đẩy ngã sang bên hơn người đứng chụm hai chân?
4. Chiếc tủ chứa nhiều sách nặng. Tủ dễ bị lật hơn khi sách ở ngăn kéo trên cùng hay ở ngăn kéo dưới cùng? Hãy giải thích.
5. Trong hai lần nhảy, khối tâm của vận động viên nhảy cao lên tới cùng một độ cao đỉnh. Hãy giải thích cách cô có thể vượt qua xà cao hơn ở một trong hai lần.
:::
