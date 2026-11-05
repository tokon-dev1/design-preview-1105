#!/usr/local/bin/perl --
use KCatch qw( source );

use CGI;

#require "./inqprivacy.pl";
# This was included into the form.

$co = new CGI;

$baseprotocol="http://";
$baseprotocol_ssl="https://";

$baseurl=$baseprotocol . 'www.quest.co.jp'; # 本番時要編集
#$basepurl=$baseprotocol . '192.168.64.4';

$basepath=$baseurl . '/empinfo';

$actionp='./rsend_conf.cgi';
$charset='x-euc-jp';
#$charset='Shift_JIS';

$subject = $co->param('num');
@ary1=();
@ary2=();
@ary3=();

# This was instead from a privacy-informaton as inqprivacy.pl
require "./agreement.pl";








########################################################################################
# 経験者採用一時中断の為、強制的に中断メッセージを表示。再開時は以下をコメントアウトする

########################################################################################
#print << "END_OF_HTML";
#				Content-type: text/html
#
#				<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN" 
#				    "http://www.w3.org/TR/html4/loose.dtd"> 
#
#				<html>
#				<head>
#				<meta http-equiv="Content-Type" content="text/html; charset=EUC-JP">
#				<meta name="description" content="株式会社クエストの経験者の採用情報ページ">
#				<meta name="keywords" content="募集要項,クエスト,採用情報,経験者,中途採用,応募,募集">
#				<title>募集要項｜経験者採用情報｜応募フォーム</title>
#				<script language="JavaScript" type="text/JavaScript">
#				<!--
#				function MM_swapImgRestore() { //v3.0
#				var i,x,a=document.MM_sr; for(i=0;a&&i<a.length&&(x=a[i])&&x.oSrc;i++) x.src=x.oSrc;
#				}
#
#				function MM_preloadImages() { //v3.0
#				var d=document; if(d.images){ if(!d.MM_p) d.MM_p=new Array();
#				var i,j=d.MM_p.length,a=MM_preloadImages.arguments; for(i=0; i<a.length; i++)
#				if (a[i].indexOf("#")!=0){ d.MM_p[j]=new Image; d.MM_p[j++].src=a[i];}}
#				}
#
#				function MM_findObj(n, d) { //v4.01
#				var p,i,x;  if(!d) d=document; if((p=n.indexOf("?"))>0&&parent.frames.length) {
#				d=parent.frames[n.substring(p+1)].document; n=n.substring(0,p);}
#				if(!(x=d[n])&&d.all) x=d.all[n]; for (i=0;!x&&i<d.forms.length;i++) x=d.forms[i][n];
#				for(i=0;!x&&d.layers&&i<d.layers.length;i++) x=MM_findObj(n,d.layers[i].document);
#				if(!x && d.getElementById) x=d.getElementById(n); return x;
#				}
#
#				function MM_swapImage() { //v3.0
#				var i,j=0,x,a=MM_swapImage.arguments; document.MM_sr=new Array; for(i=0;i<(a.length-2);i+=3)
#				if ((x=MM_findObj(a[i]))!=null){document.MM_sr[j++]=x; if(!x.oSrc) x.oSrc=x.src; x.src=a[i+2];}
#				}
#				//-->
#				</script>
#				<link href="../../empinfo/experienced/css/maincss.css" rel="stylesheet" type="text/css">
#				<link href="../../empinfo/experienced/css/link02.css" rel="stylesheet" type="text/css">
#
#				<style type="text/css">
#				body {
#				background-image: url(../../empinfo/experienced/img/back-ground.gif);
#				margin-left: 12px;
#				margin-top: 0px;
#				}
#				.style1 {font-weight: bold}
#				-->
#				</style>
#				</head>
#
#				<body onLoad="MM_preloadImages('../../empinfo/experienced/img/header_home2.gif','../../empinfo/experienced/img/header_map2.gif','../../empinfo/experienced/img/header_info2.gif','../../empinfo/experienced/img/footer01b.gif','../../empinfo/experienced/img/footer02b.gif','../../empinfo/experienced/img/footer03b.gif','../../empinfo/experienced/img/cotents_bt01b.gif','../../empinfo/experienced/img/cotents_bt02b.gif','../../empinfo/experienced/img/menubt01b.gif','../../empinfo/experienced/img/menubt02b.gif','../../empinfo/experienced/img/menubt03b.gif','../../empinfo/experienced/img/menubt05b.gif','img/back02.gif','../../empinfo/experienced/img/menubt00b.gif')">
#				<a name="pagetop"></a>
#				<table width="774" border="0" cellspacing="0" bgcolor="#FFFFFF">
#				<tr>
#				<td>
#				<!-- ヘッダとナビゲーションここから -->
#				<table width="760" border="0" align="center" cellpadding="0" cellspacing="0">
#				<tr>
#				<td width="435" rowspan="2" valign="bottom"><a href="$basepath/index.html" target="_self"><img src="../../empinfo/experienced/img/quest_logo.gif" width="123" height="31" alt="採用情報トップページへ戻る" border="0" name="quest_logo"></a><img src="../../empinfo/experienced/img/spacer.gif" width="1" height="1" alt="ページの先頭"></td>
#				<td valign="bottom"><a href="#main"><img src="../../empinfo/experienced/img/spacer.gif" width="1" height="12" alt="本文へジャンプ" border="0"></a><a href="#menu"><img src="../../empinfo/experienced/img/spacer.gif" width="1" height="12" alt="経験者採用情報のメニューへジャンプ" border="0"></a></td>
#				</tr>
#				<tr>
#				<td valign="bottom">
#				<a href="$baseurl/index.html" target="_self" onMouseOver="MM_swapImage('Image3','','../../empinfo/experienced/img/header_home2.gif',1)" onMouseOut="MM_swapImgRestore()"><img src="../../empinfo/experienced/img/header_home1.gif" alt="株式会社クエストホームページ" name="Image3" width="161" height="19" border="0"></a><a href="$basepath/map.html" target="_self" onMouseOver="MM_swapImage('Image4','','../../empinfo/experienced/img/header_map2.gif',1)" onMouseOut="MM_swapImgRestore()"><img src="../../empinfo/experienced/img/header_map1.gif" alt="サイトマップ" name="Image4" width="87" height="19" border="0"></a><a href="$basepath/mail/mail.html" target="_self" onMouseOver="MM_swapImage('Image5','','../../empinfo/experienced/img/header_info2.gif',1)" onMouseOut="MM_swapImgRestore()"><img src="../../empinfo/experienced/img/header_info1.gif" alt="お問い合せ" name="Image5" width="73" height="19" border="0"></a></td>
#				</tr>
#				</table>
#				<center>
#				<!-- ヘッダとナビゲーションここまで -->
#
#				</center>
#				<table width="756" border="0" align="center" cellspacing="1" bgcolor="#000099">
#				<tr>
#				<td valign="top" bgcolor="#FFFFFF">
#				<img src="../../empinfo/experienced/img/header.gif" alt="経験者採用情報" width="756" height="47"><br>
#				<table width="756" border="0" cellpadding="2" cellspacing="0" bgcolor="#CCCCCC">
#				<tr>
#				<td class="copy02 style1">　現在位置：<a href="$basepath/index.html" target="_self">トップ</a> <img src="../../empinfo/experienced/img/gt.gif" alt="の中の" width="13" height="11" align="absbottom"> <a href="$basepath/experienced/index.htm" target="_self">経験者採用情報</a> <img src="../../empinfo/experienced/img/gt.gif" alt="の中の" width="13" height="11" align="absbottom"> <a href="$basepath/experienced/recruit/index.htm" target="_self">募集要項</a> <img src="../../empinfo/experienced/img/gt.gif" alt="の中の" width="13" height="11" align="absbottom">経験者採用応募フォーム</td>
#				</tr>
#				</table>
#				<!-- 本文ここから -->
#				<a name="main"><img src="../../empinfo/experienced/img/spacer.gif" alt="ここから本文" width="1" height="1"></a>
#				<table width="756" border="0" cellspacing="0" cellpadding="0">
#				<tr>
#				<td><img src="../../empinfo/experienced/recruit/img/title-r.jpg" alt="募集要項：応募フォーム" width="756" height="95"></td>
#				</tr>
#				</table>
#				<!-- ヘッダとナビゲーション終了 -->
#
#
#				<A name="maincont"><IMG src="../../common/images/spacer.gif" alt="ここから本文" width="1" height="1"></A>
#
#				<table width="756" border="0" cellspacing="0" cellpadding="0">
#				  <tr>
#					<td>　</td>
#					<td valign="top">
#					  現在中断しています
#					</td>
#					<td class="copy06">
#					  <br>
#					  <br>
#					  <br>
#					  <br>
#					  <br>
#					  <br>
#					  <br>
#					  <br>
#					  <br>
#					  <br>
#					  <br>
#					  <br>
#					  <br>
#					  <br>
#					  <br>
#					  <br>
#					  <br>
#					  <br>
#					  <br>
#					  <br>
#					</td>
#				  </tr>
#				  <tr>
#					<td><img src="../../common/images/spacer.gif" width="10" height="1"></td>
#					<td><img src="../../common/images/spacer.gif" width="60" height="1"></td>
#					<td><img src="../../common/images/spacer.gif" width="500" height="1"></td>
#				  </tr>
#				</table>
#
#				<!-- #content 終了 -->
#
#
#
#				<!-- 経験者採用情報メニューここから -->
#				<a name="menu"></a>
#				<table width="760" border="0" align="center" cellpadding="0" cellspacing="0">
#				<tr>
#				<td><a href="$basepath/experienced/index.htm" onMouseOut="MM_swapImgRestore()" onMouseOver="MM_swapImage('Image19','','../../empinfo/experienced/img/menubt01b.gif',1)"><img src="../../empinfo/experienced/img/menubt01a.gif" alt="経験者採用情報トップ" name="Image19" width="152" height="30" border="0"></a><a href="$basepath/experienced/interview/index.htm" target="_self" onMouseOver="MM_swapImage('Image20','','../../empinfo/experienced/img/menubt02b.gif',1)" onMouseOut="MM_swapImgRestore()"><img src="../../empinfo/experienced/img/menubt02a.gif" alt="社員インタビュー" name="Image20" width="152" height="30" border="0"></a><a href="$basepath/experienced/zadankai/index.htm" target="_self" onMouseOver="MM_swapImage('Image21','','../../empinfo/experienced/img/menubt03b.gif',1)" onMouseOut="MM_swapImgRestore()"><img src="../../empinfo/experienced/img/menubt03a.gif" alt="社員座談会" name="Image21" width="152" height="30" border="0"></a><a href="$basepath/experienced/recruit/index.htm" target="_self" onMouseOver="MM_swapImage('Image23','','../../empinfo/experienced/img/menubt05b.gif',1)" onMouseOut="MM_swapImgRestore()"><img src="../../empinfo/experienced/img/menubt05a.gif" alt="募集要項" name="Image23" width="152" height="30" border="0"></a><a href="$basepath/index.html" onMouseOut="MM_swapImgRestore()" onMouseOver="MM_swapImage('Image191','','../../empinfo/experienced/img/menubt00b.gif',1)"><img src="../../empinfo/experienced/img/menubt00a.gif" alt="採用情報トップページへ戻る" name="Image191" width="152" height="30" border="0" id="Image191"></a></td>
#				</tr>
#				</table>
#				<a href="#pagetop"><img src="img/spacer.gif" alt="ページトップへ" width="10" height="5" border="0"></a><br>
#				<!-- 経験者採用情報メニューここまで -->
#
#				<!-- フッターここから -->
#				<table width="760" border="0" align="center" cellpadding="0" cellspacing="0">
#				<tr>
#				<td valign="bottom"><a href="$basepath/isms.html" onMouseOut="MM_swapImgRestore()" onMouseOver="MM_swapImage('isms','','../../empinfo/experienced/img/footer01b.gif',1)" target="_self"><img name="isms" border="0" src="../../empinfo/experienced/img/footer01a.gif" width="150" height="25" alt="情報セキュリティ基本方針"></a><a href="$basepath/privacy.html" onMouseOut="MM_swapImgRestore()" onMouseOver="MM_swapImage('privacy','','../../empinfo/experienced/img/footer02b.gif',1)" target="_self"><img name="privacy" border="0" src="../../empinfo/experienced/img/footer02a.gif" width="108" height="25" alt="個人情報保護方針"></a></td>
#				<td width="265" class="copy01"><div align="center"><img src="../../empinfo/img/footer04.gif" width="265" height="25" alt="Allrights reserved, copyright, Quest Co., Ltd." name="copy"></div></td>
#				<td width="95" valign="bottom"><a href="http://www.jasdaq.co.jp/ir/show.do?stock=2332&type=00&lang=J" target="_blank"><img src="../../empinfo/experienced/img/footer05.gif" width="95" height="25" border="0" name="jasdaq" alt="jasdaq"></a></td>
#				</tr>
#				</table>
#				<!-- フッターここまで -->
#				</td>
#				</tr>
#				</table>
#
#				</body>
#				</html>
#END_OF_HTML
#				
#				exit;
########################################################################################














# タイトルが無ければ、情報保護方針を表示する。
# This was included into the form.
#if($subject ne ''){
#	&inqprivacy::privacymessage('./r-form2.cgi', 'subject',"$subject");
#	exit;
#}
#

if(length($subject) == 0){
  $subject = $co->param('subject');		#Subject


  $na_kan  = $co->param('na_kan');		#氏名(漢字)
  $na_huri = $co->param('na_huri');		#氏名(ふりがな)
  $replyto = $co->param('replyto');		#E-mailアドレス
  $nen     = $co->param('nen');			#生年月日

  $tuki    = $co->param('tuki');		#
  $niti    = $co->param('niti');		#
  $postnum = $co->param('postnum');		#郵便番号

  $addres  = $co->param('addres');		#住所

  $tel     = $co->param('tel');			#TEL
  $tel_k   = $co->param('tel_k');		#携帯
  
  $kreki1  = $co->param('kreki1');		#現在状況
  if($kreki1 eq '求職中'){
	$su1 = 1;
  }else{
	$su1 = 0;
  }
  $kreki2  = $co->param('kreki2');		#社名
  $kreki3  = $co->param('kreki3');		#在籍期間
  $kreki4  = $co->param('kreki4');		#年、月

  $kreki5  = $co->param('kreki5');		#職務内容
  $kreki6  = $co->param('kreki6');		#社名1
  $kreki7  = $co->param('kreki7');		#在籍期間
  $kreki8  = $co->param('kreki8');		#年、月

  $kreki9  = $co->param('kreki9');		#〜
  $kreki10 = $co->param('kreki10');		#年、月

  $kreki11 = $co->param('kreki11');		#職務内容
  $kreki12 = $co->param('kreki12');		#社名2
  $kreki13 = $co->param('kreki13');		#在籍期間
  $kreki14 = $co->param('kreki14');		#年、月

  $kreki15 = $co->param('kreki15');		#〜
  $kreki16 = $co->param('kreki16');		#年、月

  $kreki17 = $co->param('kreki17');		#職務内容
  $kreki18 = $co->param('kreki18');		#社名
  $kreki19 = $co->param('kreki19');		#在籍期間
  $kreki20 = $co->param('kreki20');		#年、月

  $kreki21 = $co->param('kreki21');		#〜
  $kreki22 = $co->param('kreki22');		#年、月

  $kreki23 = $co->param('kreki23');		#職務内容
  $kreki24 = $co->param('kreki24');		#在籍社数

  
  $toi1 = $co->param('toi1');	#当社をどのように知ったか
  if($toi1 eq '求人誌'){
	$su2 = 0;
  }elsif($toi1 eq '求人ポータルサイト'){
	$su2 = 1;
  }elsif($toi1 eq '知人'){
	$su2 = 2;
  }elsif($toi1 eq 'その他'){
	$su2 = 3;
  }
  $toi2 = $co->param('toi2');	#転職可能時期

  if($toi2 eq '今すぐ'){
	$su3 = 0;
  }elsif($toi2 eq '希望日'){
	$su3 = 1;
  }elsif($toi2 eq '未定'){
	$su3 = 2;
  }
  $toi3 = $co->param('toi3');	#希望日

  $toi4 = $co->param('toi4');	#年、月

  $toi5 = $co->param('toi5');	#転職動機
  $toi6 = $co->param('toi6');	#取り組みたい職務内容
  $toi7 = $co->param('toi7');	#保有資格
  $toi8 = $co->param('toi8');	#質問

  $toi9 = $co->param('toi9');	#同意する

  
  $ary1[$su1] = 'SELECTED';
  if($toi1 ne ''){
	$ary2[$su2] = 'CHECKED';
  }
  if($toi2 ne ''){
	$ary3[$su3] = 'CHECKED';
  }
}

if($toi9 eq '1'){
	$toi9_onoff = 'checked';
}else{
	$toi9_onoff = '';
}

require "./html_header.pl";

#
#2018
#
my $param1 = $co->param('mid');
if($param1 eq '1'){
	$subject='インフラエンジニア';
}elsif($param1 eq '2'){
	$subject='開発系エンジニア';
}elsif($param1 eq '3'){
	$subject='経理';
}else{
	$subject='その他';
}

print << "END_OF_HTML";

	<div id="main" class="wrapper">
	<div id="primary" class="site-content">
		<div id="content" role="main">
		
		
	<article id="post-1" class="post-1 post type-post status-publish format-standard hentry category-1">
				<header class="bosyu-youko-header-form">
				<div class="top-message">
					<div class="site-seal">
						<span id="ss_gmo_img_wrapper_115-57_image_ja">
						<a href="https://jp.globalsign.com/" target="_blank" rel="nofollow">
						<img alt="SSL　GMOグローバルサインのサイトシール" border="0" id="ss_img" src="//seal.globalsign.com/SiteSeal/images/gs_noscript_115-57_ja.gif">
						</a>
						</span>
						<script type="text/javascript" src="//seal.globalsign.com/SiteSeal/gmogs_image_115-57_ja.js" defer="defer"></script>
					</div>
					クエストでは、「GMOグローバルサイン株式会社」の「SSL（Secure Socket Layer）」を使用しています。<br>
					お問い合わせフォームより送信される情報はSSLプロトコルにより暗号化されます。<br>
				</div>
				</header><!-- .entry-header -->

				<div class="entry-content">
				<div class="top-content">
					<div class="bosyu-youko-box">
						
<form name="form1" method="post" action="$actionp" enctype="multipart/form-data">
						<div class="youko-form-body clear">


	<div>
		<div class="youko-parag-full"><div><p>エントリーフォーム
			<span class="parag-comment">半角カタカナは使用しないで下さい。<font color="red"><STRONG>※</STRONG></font>は必ずご記入下さい。&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;【TEL】人事総務部採用担当 03-3453-1181</span>
		</p></div></div>
	</div>


	<input type="hidden" name="param1" value="$param1">
	<input type="hidden" name="subject" value="$subject">

	<div>
		<div class="youko-tb-left"><div><p>希望職種</p></div></div>
		<div class="youko-tb-right"><div><p> $subject</p></div></div>
	</div>

	<div>
		<div class="youko-tb-left"><div><p><font color="red"><STRONG>※</STRONG></font>姓名</p></div></div>
		<div class="youko-tb-right"><div><p><input type="text" id="na_kan" name="na_kan" size="20" value="$na_kan"></p></div></div>
	</div>

	<div>
		<div class="youko-tb-left cancat-above"><div><p><font color="red"><STRONG>※</STRONG></font>フリガナ</p></div></div>
		<div class="youko-tb-right cancat-above"><div><p><input type="text" id="na_huri" name="na_huri" size="20" value="$na_huri"></p></div></div>
  	</div>
  	
  	<div>
		<div class="youko-tb-left cancat-above"><div><p><font color="red"><STRONG>※</STRONG></font>メールアドレス</p></div></div>
		<div class="youko-tb-right cancat-above"><div><p><input type="text" id="replyto" name="replyto" size="50" value="$replyto">  <font color="red"><STRONG>【半角】</STRONG></font></p></div></div>
  	</div>

	<div>
		<div class="youko-tb-left cancat-above"><div><p><font color="red"><STRONG>※</STRONG></font>生年月日(西暦)</p></div></div>
		<div class="youko-tb-right cancat-above"><div><p>
		<input type="text" name="nen"  size="4" MAXLENGTH="4" value="$nen">年　
		<input type="text" name="tuki" size="2" MAXLENGTH="2" value="$tuki">月　
		<input type="text" name="niti" size="2" MAXLENGTH="2" value="$niti">日
		</p></div></div>
	</div>
	
	<div>
		<div class="youko-tb-left cancat-above"><div><p><font color="red"><STRONG>※</STRONG></font>郵便番号</p></div></div>
		<div class="youko-tb-right cancat-above"><div><p><input type="text" name="postnum" size="10" MAXLENGTH="8" value="$postnum"></p></div></div>
	</div>

	<div>
		<div class="youko-tb-left cancat-above"><div><p><font color="red"><STRONG>※</STRONG></font>住所</p></div></div>
		<div class="youko-tb-right cancat-above"><div><p><input type="text" id="addres" name="addres" size="72" value="$addres"></p></div></div>
	</div>

	<div>
		<div class="youko-tb-left cancat-above"><div><p><font color="red"><STRONG>※</STRONG></font>電話番号<br /><span class="moji12px">どちらか一方は必須</span></p></div></div>
		<div class="youko-tb-right cancat-above"><div><p>
		<p class="tel">自宅  <input type="text" name="tel" size="18" MAXLENGTH="13" value="$tel">　　</p>
		<p class="tel">携帯電話  <input type="text" name="tel_k" size="18" MAXLENGTH="13" value="$tel_k"></p>
		</p></div></div>
	</div>
	
	<div>
		<div class="youko-parag-full"><div><p>職務経歴</p></div></div>
	</div>
	
	<div>
		<div class="youko-tb-left"><div><p><font color="red"><STRONG>※</STRONG></font>現在の状況</p></div></div>
		<div class="youko-tb-right"><div><p>
			<select name="kreki1" size="1" class="label-bttn">
			  <option value = "在職中 " $ary1[0]>在職中</option>
			  <option value = "求職中"  $ary1[1]>求職中</option>
			</select>
		</p></div></div>
	</div>

	<div>
	<div class="youko-tb-left cancat-above"><div><p>現在の職務経歴<br />
		<span class="moji12px">※2000文字程度</span>
		</p></div></div>
		<div class="youko-tb-right cancat-above">
		
END_OF_HTML
$del = << "END_OF_HTML";
		<div><p>
		社名<input type="text" name="kreki2" size="50" value="$kreki2">
		</p></div>
		<div><p>
		在籍期間</TD>
			<input type="text" name="kreki3" size="4" MAXLENGTH="4" value="$kreki3">年　
			<input type="text" name="kreki4" size="2" MAXLENGTH="2" value="$kreki4">月　〜　現在まで
		</p></div>
END_OF_HTML
print << "END_OF_HTML";
		<div><p>
		<span class="moji12px">現段階で社名公開がご不都合の場合は伏せていただいて結構です。</span><br />
		職務内容 <textarea name="kreki5" cols="50" rows="3">$kreki5</textarea>
		</p></div></div>
	</div>
END_OF_HTML
$del = << "END_OF_HTML";
	<div>
	<div class="youko-tb-left"><div><p>過去の職務経歴<br />
		<font color="red"><STRONG>※</STRONG></font>求職中の方は1社入力必須
		</p></div></div>
		<div class="youko-tb-right">
		<div><p>
		社名<input type="text" name="kreki6" size="50" value="$kreki6">
		</p></div>
		<div><p>
		在籍期間
			<input type="text" name="kreki7"  size="4" MAXLENGTH="4" value="$kreki7">年　
			<input type="text" name="kreki8"  size="2" MAXLENGTH="2" value="$kreki8">月　〜　
			<input type="text" name="kreki9"  size="4" MAXLENGTH="4" value="$kreki9">年　
			<input type="text" name="kreki10" size="2" MAXLENGTH="2" value="$kreki10">月
		</p></div>
		<div><p>
		職務内容<textarea name="kreki11" rows="3">$kreki11</textarea>
		</p></div>
		
		<div><p>
		社名<input type="text" name="kreki12" size="50" value="$kreki12">
		</p></div>
		<div><p>
		在籍期間
			<input type="text" name="kreki13" size="4" MAXLENGTH="4" value="$kreki13">年　
			<input type="text" name="kreki14" size="2" MAXLENGTH="2" value="$kreki14">月　〜　
			<input type="text" name="kreki15" size="4" MAXLENGTH="4" value="$kreki15">年　
			<input type="text" name="kreki16" size="2" MAXLENGTH="2" value="$kreki16">月
		</p></div>
		<div><p>
		職務内容<textarea name="kreki17" cols="50" rows="3">$kreki17</textarea>
		</p></div>
		
		<div><p>
		社名<input type="text" name="kreki18" size="50" value="$kreki18">
		</p></div>
		<div><p>
		在籍期間
			<input type="text" name="kreki19" size="4" MAXLENGTH="4" value="$kreki19">年　
			<input type="text" name="kreki20" size="2" MAXLENGTH="2" value="$kreki20">月　〜　
			<input type="text" name="kreki21" size="4" MAXLENGTH="4" value="$kreki21">年　
			<input type="text" name="kreki22" size="2" MAXLENGTH="2" value="$kreki22">月
		</p></div>
		<div><p>
		職務内容<textarea name="kreki23" cols="50" rows="3">$kreki23</textarea>
		</p></div>
		</div>
	</div>
END_OF_HTML
print << "END_OF_HTML";
	<div>
		<div class="youko-tb-left"><div><p>在籍社数</p></div></div>
		<div class="youko-tb-right"><div><p><input type="text" name="kreki24" size="2" MAXLENGTH="2" value="$kreki24"> 社</p></div></div>
	</div>

	<div>
		<div class="youko-parag-full"><div><p>アンケート</p></div></div>
	</div>
	
	<div>
		<div class="youko-tb-left"><div><p>
		    <font color="red"><STRONG>※</STRONG></font>当社をどのようにして知りましたか。
		</p></div></div>
		<div class="youko-tb-right"><div><p>
		  <INPUT TYPE="radio" id="toi1s1" NAME="toi1" class="label-bttn" VALUE="求人誌" $ary2[0]>
		  <label for="toi1s1" class="label-bttn">求人誌</label>　　
		  <INPUT TYPE="radio" id="toi1s2" NAME="toi1" class="label-bttn" VALUE="求人ポータルサイト" $ary2[1]>
		  <label for="toi1s2" class="label-bttn">求人ポータルサイト</label>　　
		  <INPUT TYPE="radio" id="toi1s3" NAME="toi1" class="label-bttn" VALUE="知人" $ary2[2]>
		  <label for="toi1s3" class="label-bttn">知人</label>　　
		  <INPUT TYPE="radio" id="toi1s4" NAME="toi1" class="label-bttn" VALUE="その他" $ary2[3]>
		  <label for="toi1s4" class="label-bttn">その他</label>
		</p></div></div>
	</div>	  
END_OF_HTML
$del = << "END_OF_HTML";
	<div>
		<div class="youko-tb-left"><div><p>
			<font color="red"><STRONG>※</STRONG></font>転職可能\時期
		</p></div></div>
		<div class="youko-tb-right"><div><p>
		  <INPUT TYPE="radio" NAME="toi2" VALUE="今すぐ" $ary3[0]>
		  今すぐ　　
		  <INPUT TYPE="radio" NAME="toi2" VALUE="希望日" $ary3[1]>
		  希望日(
			<input type="text" name="toi3" size="4" MAXLENGTH="4" value="$toi3">年
			<input type="text" name="toi4" size="2" MAXLENGTH="2" value="$toi4">月頃)
		  　　<INPUT TYPE="radio" NAME="toi2" VALUE="未定" $ary3[2]>
		  未定
		</p></div></div>
	</div>	  
	  
	<div>
		<div class="youko-tb-left"><div><p>
		<font color="red"><STRONG>※</STRONG></font>転職動機
		</p></div></div>
		<div class="youko-tb-right"><div><p>
		  <textarea name="toi5" cols="50" rows="3">$toi5</textarea>
		</p></div></div>
	</div>	  
	  
	<div>
		<div class="youko-tb-left"><div><p>
		<font color="red"><STRONG>※</STRONG></font>弊社で取り組みたい職務内容
		</p></div></div>
		<div class="youko-tb-right"><div><p>
		  <textarea name="toi6" cols="50" rows="3">$toi6</textarea>
		</p></div></div>
	</div>	  
END_OF_HTML
print << "END_OF_HTML";
	<div>
		<div class="youko-tb-left"><div><p>
		保有資格
		</p></div></div>
		<div class="youko-tb-right"><div><p>
		  <textarea name="toi7" cols="50" rows="3">$toi7</textarea>
		</p></div></div>
	</div>	  
	  
	<div>
		<div class="youko-tb-left"><div><p>
		  ご質問がありましたら何でもお尋ねください。
		</p></div></div>
		<div class="youko-tb-right"><div><p>
		  <textarea name="toi8" cols="50" rows="3">$toi8</textarea>
		</p></div></div>
	</div>	  
  
	<div>
		<div class="youko-parag-full"><div><p>個人情報のお取り扱いについて</p></div></div>
	</div>
	<div>
		<div class="youko-tb-left"><div><p>
		  内容をご理解いただき、同意の上、ご応募いただきますようお願いいたします。
		</p></div></div>
		<div class="youko-tb-right">
			<div class="agreement"><pre>$agreement</pre></div>
			<div class="cancat-above"><p><font color="red"><STRONG>※</STRONG></font><input type="checkbox" id="toi9sw" name="toi9" class="label-bttn" value="1" $toi9_onoff><label for="toi9sw" class="label-bttn">同意する</label>
			</p></div>
		</div>
	</div>	  
<!-- #content 終了 -->

						</div><!-- .youko-body -->
						
						<div class="youko-footer">
						  <div>
							<div class="youko-ft"><div class="button-go"><button type="submit" class="entry-button" value="応募する"><img src="./images/entry_btn_arrows.png">　応募する</button></div></div>
						  </div>
						</div><!-- .youko-footer -->
</FORM>
					</div><!-- .bosyu-youko-box -->
					
				</div><!-- top-content -->
			
				</div><!-- .entry-content -->
	</article><!-- #post -->
			
		</div><!-- #content -->
	</div><!-- #primary -->
	</div><!-- #main .wrapper -->
	
END_OF_HTML

#require "./html_footer.pl";

