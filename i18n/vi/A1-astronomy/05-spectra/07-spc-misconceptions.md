---
title: Những quan niệm sai về quang phổ
source: content/A1-astronomy/05-spectra/07-spc-misconceptions.md
source_hash: "6e2d9ba5"
translator: agent:m1ch12
reviewed_by: ""
---

Gần như tất cả những gì các nhà thiên văn nhận được từ một ngôi sao là ánh sáng của nó. Vì thế hiểu sai về ánh sáng sẽ dẫn đến hiểu sai về ngôi sao, và có những cách hiểu sai về ánh sáng rất phổ biến. Mỗi khung dưới đây nêu một cách hiểu sai, nói vì sao nó sai, và chỉ đến mục giải đáp nó.

::: misconception mis:spc-red-hot (Sao đỏ thì nóng và sao lam thì nguội)
"Đỏ là nóng còn lam là lạnh, như trên vòi nước." Với vật phát sáng thì ngược lại. Betelgeuse màu đỏ, có chỉ số màu $B - V = 1{,}85$. Rigel màu trắng ngả lam, có $B - V = -0{,}03$ [@hoffleit1991]. Sao nào nóng hơn? Theo định luật Wien, @eq:spc-wien, đỉnh phổ của vật đen dời về phía bước sóng ngắn hơn khi vật nóng lên. Vậy sao đỏ là sao nguội hơn, còn sao lam là sao nóng hơn, @sec:spc-blackbody. Dấu đỏ và dấu lam trên vòi nước là quy ước cho con người, không phải định luật của ánh sáng.
:::

::: misconception mis:spc-line-gap (Các vạch tối là những khe không có ánh sáng)
"Vạch tối là chỗ trong quang phổ mà ngôi sao không phát ra chút ánh sáng nào." Thật ra các vạch chỉ tối khi đặt cạnh vùng sáng chói xung quanh. Ngay cả ở tâm vạch D2 của natri, thông lượng của Mặt Trời vẫn bằng 4,5 phần trăm nền liên tục. Ở tâm vạch D1, con số này là 5,3 phần trăm [@kurucz2005], @fig:spc-mis-line-depth. Vậy vì sao lại có vạch? Lớp khí bên trên bề mặt Mặt Trời lấy đi ánh sáng ở các bước sóng này. Nó phát lại một phần, nhưng vì nguội hơn các lớp bên dưới nên nó phát ra ít hơn, @sec:spc-sun-lines.
:::

::: figure fig:spc-mis-line-depth {fig=a1-05-mis-line-depth width=0.8}
Các vạch D của natri trong atlas Kitt Peak của Mặt Trời nhìn như một ngôi sao, ở bước đầy đủ $\qty{0.0005}{nm}$ của nó [@kurucz2005]: thông lượng chia cho nền liên tục theo bước sóng trong không khí. Các chấm đánh dấu đáy của hai vạch, 0,045 với D2 ở $\qty{588.995}{nm}$ và 0,053 với D1 ở $\qty{589.592}{nm}$. Không vạch nào xuống đến không.
:::

::: misconception mis:spc-colour-makeup (Màu của một ngôi sao cho biết thành phần của nó)
"Sao lam được làm từ những nguyên tố khác với sao đỏ." Thật ra màu của vật nóng là do nhiệt độ của nó, @sec:spc-blackbody. Que cời bằng sắt trong lửa phát sáng đỏ, rồi cam, rồi trắng ngả vàng khi nóng dần lên, mà lúc nào nó cũng vẫn là sắt. Muốn biết thành phần, hãy nhìn vào các vạch chứ không phải màu của ánh sáng phát ra. Mỗi nguyên tố có các bước sóng riêng, nên các vạch của hiđrô, natri và sắt được nhận ra nhờ vị trí của chúng trong quang phổ, @sec:spc-lines.
:::

::: misconception mis:spc-doppler-colour (Một ngôi sao đi ra xa trông đỏ hơn)
"Ngôi sao đi ra xa ta trông đỏ hơn, còn ngôi sao lại gần trông lam hơn." Dịch chuyển Doppler đúng là nhân mọi bước sóng với $1 + z$. Nhưng với một ngôi sao thì $z$ nhỏ, còn ánh sáng ngôi sao phát ra là một đường cong rộng. Ở $\qty{100}{km/s}$, gần bằng vận tốc xuyên tâm của sao Barnard, $z = 3{,}3 \times 10^{-4}$. Khi đó đỉnh phổ của vật đen 5772 K chỉ dời từ $\qty{502.0}{nm}$ đến $\qty{502.2}{nm}$, @fig:spc-mis-doppler-colour. Mắt không thể thấy điều đó. Độ dịch hiện ra trong các vạch hẹp, đo bằng máy chụp phổ, @sec:spc-doppler.
:::

::: figure fig:spc-mis-doppler-colour {fig=a1-05-mis-doppler-colour width=1}
Ánh sáng phát ra của một vật đen ở 5772 K theo định luật Planck, mỗi đường cong chia cho đỉnh của chính nó, theo bước sóng. Đường cong của một nguồn đi ra xa với tốc độ $\qty{100}{km/s}$ nằm trùng lên đường cong khi đứng yên: đỉnh của nó chỉ dời $\qty{0.2}{nm}$. Chỉ một dịch chuyển đỏ 0,1, như với một thiên hà ở xa, mới dời đỉnh đi $\qty{50}{nm}$, từ $\qty{502}{nm}$ đến $\qty{552}{nm}$. Dải tô màu là ánh sáng nhìn thấy.
:::

::: misconception mis:spc-hot-gas (Một chất khí nóng luôn cho một quang phổ liên tục)
"Mọi thứ nóng đều phát sáng đủ mọi màu." Chất rắn, chất lỏng hay chất khí đặc khi nóng thì đúng như vậy. Nhưng chất khí loãng khi nóng thì không: nó cho các vạch sáng trên nền tối, ở các bước sóng của các nguyên tử trong nó. Bạn có thể thấy điều này ngay trên đường phố. Đèn đường natri kiểu cũ cho các vạch D màu vàng và gần như không gì khác, @fig:spc-predict, còn biển hiệu neon cho các vạch đỏ của neon. Đây là một trong ba định luật Kirchhoff, @sec:spc-lines.
:::

::: misconception mis:spc-black-body (Vật đen thì có màu đen)
"Vật đen là vật có màu đen." Cái tên chỉ nói rằng vật hấp thụ mọi ánh sáng chiếu tới và không phản xạ chút nào. Vật vẫn phát sáng, theo nhiệt độ của chính nó. Vậy sao nó trông đen? Ở nhiệt độ phòng, $\qty{300}{K}$, ánh sáng nó phát ra có đỉnh gần $\qty{9.7}{\mu m}$ trong vùng hồng ngoại theo @eq:spc-wien. Mắt không thấy được ánh sáng ấy, nên vật trông đen. Mặt Trời phát sáng gần như một vật đen ở 5772 K, và là vật sáng nhất trên bầu trời, @sec:spc-blackbody.
:::
